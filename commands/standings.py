import click
from api import client
from api.models import Standing
from config import LEAGUE_NAMES
from utils.league import resolve_league
import display
import visualizer


@click.group()
def standings():
    """순위표 조회"""
    pass


@standings.command("show")
@click.argument("league")
def standings_show(league):
    """리그 순위표를 테이블로 출력합니다.\n\n예: standings show pl"""
    league_id = resolve_league(league)
    try:
        data = client.get(f"/competitions/{league_id}/standings")
    except RuntimeError as e:
        display.error(str(e))
        raise SystemExit(1)

    table_data = data.get("standings", [])
    total = next((t for t in table_data if t.get("type") == "TOTAL"), None)
    if not total:
        display.error("순위 데이터를 가져올 수 없습니다.")
        raise SystemExit(1)

    rows = [Standing.from_dict(s) for s in total["table"]]
    title = LEAGUE_NAMES.get(league_id, league_id) + " 순위표"
    display.standings_table(rows, title)


@standings.command("chart")
@click.argument("league")
def standings_chart(league):
    """순위표를 막대 차트로 시각화합니다.\n\n예: standings chart pl"""
    league_id = resolve_league(league)
    try:
        data = client.get(f"/competitions/{league_id}/standings")
    except RuntimeError as e:
        display.error(str(e))
        raise SystemExit(1)

    table_data = data.get("standings", [])
    total = next((t for t in table_data if t.get("type") == "TOTAL"), None)
    if not total:
        display.error("순위 데이터를 가져올 수 없습니다.")
        raise SystemExit(1)

    rows = [Standing.from_dict(s) for s in total["table"]]
    league_name = LEAGUE_NAMES.get(league_id, league_id)
    visualizer.chart_standings(rows, league_name)
