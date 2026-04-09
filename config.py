import os
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("FOOTBALL_DATA_API_KEY", "")
BASE_URL = "https://api.football-data.org/v4"

# 리그 코드 매핑 (fuzzy 매칭 지원)
LEAGUE_MAP = {
    # 프리미어리그
    "pl": "PL", "premier": "PL", "epl": "PL", "england": "PL", "프리미어": "PL",
    # 라리가
    "pd": "PD", "laliga": "PD", "la liga": "PD", "spain": "PD", "라리가": "PD",
    # 분데스리가
    "bl1": "BL1", "bundesliga": "BL1", "germany": "BL1", "분데스": "BL1",
    # 세리에A
    "sa": "SA", "seriea": "SA", "serie a": "SA", "italy": "SA", "세리에": "SA",
    # 리그앙
    "fl1": "FL1", "ligue1": "FL1", "ligue 1": "FL1", "france": "FL1", "리그앙": "FL1",
    # 챔피언스리그
    "cl": "CL", "champions": "CL", "ucl": "CL", "챔피언스": "CL",
    # K리그 (무료 플랜 미지원 - 안내용)
    "kleague": None, "k리그": None,
}

LEAGUE_NAMES = {
    "PL": "프리미어리그 (잉글랜드)",
    "PD": "라리가 (스페인)",
    "BL1": "분데스리가 (독일)",
    "SA": "세리에A (이탈리아)",
    "FL1": "리그앙 (프랑스)",
    "CL": "UEFA 챔피언스리그",
}

CACHE_TTL = 300  # 5분
