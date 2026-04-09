import display
from config import LEAGUE_MAP


def resolve_league(code: str) -> str:
    """리그 코드/별칭을 공식 API 코드로 변환합니다. 실패 시 SystemExit(1)."""
    key = code.lower().strip()

    if key not in LEAGUE_MAP:
        available = ", ".join(sorted(set(v for v in LEAGUE_MAP.values() if v)))
        display.error(
            f"알 수 없는 리그 코드: [bold]{code}[/bold]\n"
            f"사용 가능: {available}\n"
            "약어 예: pl, pd, bl1, sa, fl1, cl"
        )
        raise SystemExit(1)

    result = LEAGUE_MAP[key]
    if result is None:
        display.error(
            f"[bold]{code}[/bold] 리그는 football-data.org 무료 플랜에서 지원되지 않습니다.\n"
            "유료 플랜 또는 공식 사이트를 이용해 주세요."
        )
        raise SystemExit(1)

    return result
