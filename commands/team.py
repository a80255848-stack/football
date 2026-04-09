import click
from api import client
from api.models import Team, Match
import display
import visualizer

# 팀 이름 → ID 빠른 매핑 (주요 팀)
TEAM_QUICK = {
    "manchester city": 65, "man city": 65,
    "manchester united": 66, "man utd": 66, "man united": 66,
    "liverpool": 64,
    "arsenal": 57,
    "chelsea": 61,
    "tottenham": 73, "spurs": 73,
    "newcastle": 67,
    "aston villa": 58,
    "real madrid": 86,
    "barcelona": 81,
    "atletico madrid": 78, "atletico": 78,
    "sevilla": 559,
    "bayern munich": 5, "bayern": 5,
    "borussia dortmund": 4, "dortmund": 4, "bvb": 4,
    "juventus": 109,
    "ac milan": 98, "milan": 98,
    "inter milan": 108, "inter": 108,
    "paris saint-germain": 524, "psg": 524,
    "napoli": 113,
}


def _find_team_id(name: str) -> int:
    key = name.lower().strip()
    if key in TEAM_QUICK:
        return TEAM_QUICK[key]
    # 부분 매칭
    for k, v in TEAM_QUICK.items():
        if key in k or k in key:
            return v
    return 0


@click.group()
def team():
    """팀 정보 및 경기 분석"""
    pass


@team.command("info")
@click.argument("name")
def team_info(name):
    """팀 정보와 최근 경기를 조회합니다.\n\n예: team info "Manchester City" """
    team_id = _find_team_id(name)
    if not team_id:
        display.error(
            f"'{name}' 팀을 찾을 수 없습니다.\n"
            "주요 팀명 예시: Liverpool, Arsenal, Barcelona, Bayern Munich, PSG"
        )
        raise SystemExit(1)

    try:
        t_data = client.get(f"/teams/{team_id}")
        m_data = client.get(f"/teams/{team_id}/matches", params={"status": "FINISHED", "limit": 5})
    except RuntimeError as e:
        display.error(str(e))
        raise SystemExit(1)

    t = Team.from_dict(t_data)
    display.team_panel(t)

    raw = m_data.get("matches", [])
    if raw:
        match_list = [Match.from_dict(m) for m in raw[-5:]]
        display.matches_table(match_list, f"{t.name} 최근 5경기")


@team.command("chart")
@click.argument("name")
def team_chart(name):
    """팀의 최근 득점/실점을 차트로 시각화합니다.\n\n예: team chart Liverpool"""
    team_id = _find_team_id(name)
    if not team_id:
        display.error(f"'{name}' 팀을 찾을 수 없습니다.")
        raise SystemExit(1)

    try:
        t_data = client.get(f"/teams/{team_id}")
        m_data = client.get(f"/teams/{team_id}/matches", params={"status": "FINISHED", "limit": 10})
    except RuntimeError as e:
        display.error(str(e))
        raise SystemExit(1)

    official_name = t_data.get("name", name)
    raw = m_data.get("matches", [])
    match_list = [Match.from_dict(m) for m in raw]
    visualizer.chart_team_matches(match_list, official_name)
