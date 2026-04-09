import requests
import json
import time
import os
import hashlib
from pathlib import Path
from config import API_KEY, BASE_URL, CACHE_TTL

CACHE_DIR = Path(__file__).parent / ".cache"


def _cache_path(key: str) -> Path:
    hashed = hashlib.sha256(key.encode("utf-8")).hexdigest()
    return CACHE_DIR / f"{hashed}.json"


def _load_cache(key: str):
    path = _cache_path(key)
    if path.exists():
        data = json.loads(path.read_text(encoding="utf-8"))
        if time.time() - data["ts"] < CACHE_TTL:
            return data["body"]
    return None


def _save_cache(key: str, body):
    CACHE_DIR.mkdir(exist_ok=True)
    path = _cache_path(key)
    path.write_text(json.dumps({"ts": time.time(), "body": body}, ensure_ascii=False), encoding="utf-8")


def get(endpoint: str, params: dict = None, no_cache: bool = False) -> dict:
    if not API_KEY:
        raise RuntimeError(
            "[bold red]API 키가 설정되지 않았습니다.[/bold red]\n"
            "1. https://www.football-data.org/client/register 에서 무료 가입\n"
            "2. 프로젝트 폴더에 .env 파일 생성 후 아래 내용 입력:\n"
            "   FOOTBALL_DATA_API_KEY=발급받은_키"
        )

    qs = ""
    if params:
        qs = "?" + "&".join(f"{k}={v}" for k, v in params.items())
    cache_key = endpoint + qs

    if not no_cache:
        cached = _load_cache(cache_key)
        if cached is not None:
            return cached

    headers = {"X-Auth-Token": API_KEY}
    url = BASE_URL + endpoint
    resp = requests.get(url, headers=headers, params=params, timeout=10)

    if resp.status_code == 429:
        raise RuntimeError("API 요청 한도 초과(10 req/min). 잠시 후 다시 시도해주세요.")
    if resp.status_code == 403:
        raise RuntimeError("API 키가 유효하지 않거나 해당 리그에 접근 권한이 없습니다.")
    if resp.status_code != 200:
        raise RuntimeError(f"API 오류 [{resp.status_code}]: {resp.text[:200]}")

    body = resp.json()
    _save_cache(cache_key, body)
    return body
