import click
from api import client
from api.models import Player, Match
import display


@click.group()
def player():
    """선수 정보 및 통계 조회"""
    pass


def _search_player(name: str) -> dict:
    """선수 이름으로 검색 (팀 목록 순회)"""
    # football-data.org 무료 플랜에서는 선수 직접 검색 API가 없음
    # persons/{id} 엔드포인트 사용을 위해 팀 roster에서 탐색
    display.console.print(f"[dim]'{name}' 검색 중...[/dim]")
    # 주요 팀 ID 목록 (프리미어리그 상위 팀)
    team_ids = [57, 65, 66, 61, 73, 64, 76, 63, 67, 58,  # EPL
                86, 81, 78, 77, 90,                        # La Liga
                5, 4, 3, 11, 6]                            # Bundesliga
    for tid in team_ids:
        try:
            data = client.get(f"/teams/{tid}")
            squad = data.get("squad", [])
            for p in squad:
                if name.lower() in p.get("name", "").lower():
                    return {"player": p, "team": data.get("name", "-")}
        except RuntimeError as e:
            if "한도 초과" in str(e) or "권한이 없습니다" in str(e):
                display.error(str(e))
                raise SystemExit(1)
            continue
    return {}


@player.command("info")
@click.argument("name")
def player_info(name):
    """선수 기본 정보를 조회합니다.\n\n예: player info Salah"""
    result = _search_player(name)
    if not result:
        display.error(f"'{name}' 선수를 찾을 수 없습니다.\n영문 이름으로 검색해 주세요 (예: Salah, Mbappe)")
        raise SystemExit(1)

    p_data = result["player"]
    p_data["currentTeam"] = {"name": result["team"]}
    p = Player.from_dict(p_data)
    display.player_panel(p)


@player.command("matches")
@click.argument("player_id", type=int)
@click.option("--limit", default=10, show_default=True, help="조회할 경기 수")
def player_matches(player_id, limit):
    """선수 ID로 최근 경기 기록을 조회합니다.\n\n예: player matches 44"""
    try:
        data = client.get(f"/persons/{player_id}/matches", params={"limit": limit})
    except RuntimeError as e:
        display.error(str(e))
        raise SystemExit(1)

    raw = data.get("matches", [])
    if not raw:
        display.console.print("[yellow]경기 기록이 없습니다.[/yellow]")
        return

    match_list = [Match.from_dict(m) for m in raw]
    display.matches_table(match_list, f"선수 #{player_id} 최근 경기")
