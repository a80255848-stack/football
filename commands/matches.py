import click
from api import client
from api.models import Match
from config import LEAGUE_NAMES
from utils.league import resolve_league
import display


@click.group()
def matches():
    """경기 결과 / 예정 경기 조회"""
    pass


@matches.command("show")
@click.argument("league")
@click.option("--live", is_flag=True, help="진행 중인 경기만 표시")
@click.option("--limit", default=10, show_default=True, help="표시할 경기 수")
@click.option("--status", default=None, help="상태 필터: FINISHED, SCHEDULED, IN_PLAY")
def matches_show(league, live, limit, status):
    """리그 경기 목록을 조회합니다.\n\n예: matches show pl --live"""
    league_id = resolve_league(league)
    params = {}
    if live:
        params["status"] = "IN_PLAY"
    elif status:
        params["status"] = status.upper()

    try:
        data = client.get(f"/competitions/{league_id}/matches", params=params if params else None)
    except RuntimeError as e:
        display.error(str(e))
        raise SystemExit(1)

    raw = data.get("matches", [])
    if not raw:
        display.console.print("[yellow]조건에 맞는 경기가 없습니다.[/yellow]")
        return

    match_list = [Match.from_dict(m) for m in raw[-limit:]]
    league_name = LEAGUE_NAMES.get(league_id, league_id)
    title = f"{league_name} {'라이브 경기' if live else '경기 목록'} (최근 {len(match_list)}경기)"
    display.matches_table(match_list, title)
