from rich.console import Console
from rich.table import Table
from rich.panel import Panel
from rich import box
from typing import List
from api.models import Standing, Match, Player, Team

console = Console()


def error(msg: str):
    console.print(Panel(msg, title="[red]오류[/red]", border_style="red"))


def success(msg: str):
    console.print(f"[green]{msg}[/green]")


def standings_table(standings: List[Standing], title: str):
    table = Table(title=title, box=box.ROUNDED, show_lines=False, header_style="bold cyan")
    table.add_column("#", justify="right", style="bold yellow", width=3)
    table.add_column("팀", style="bold white", min_width=22)
    table.add_column("경기", justify="right")
    table.add_column("승", justify="right", style="green")
    table.add_column("무", justify="right", style="yellow")
    table.add_column("패", justify="right", style="red")
    table.add_column("득점", justify="right")
    table.add_column("실점", justify="right")
    table.add_column("득실", justify="right")
    table.add_column("승점", justify="right", style="bold cyan")

    for s in standings:
        gd = f"+{s.gd}" if s.gd > 0 else str(s.gd)
        table.add_row(
            str(s.position), s.team, str(s.played),
            str(s.won), str(s.draw), str(s.lost),
            str(s.gf), str(s.ga), gd, str(s.points),
        )
    console.print(table)


def matches_table(matches: List[Match], title: str):
    table = Table(title=title, box=box.SIMPLE_HEAVY, header_style="bold cyan")
    table.add_column("날짜", style="dim", width=10)
    table.add_column("홈팀", justify="right", min_width=20)
    table.add_column("스코어", justify="center", width=9)
    table.add_column("원정팀", min_width=20)
    table.add_column("상태", justify="center", width=10)

    STATUS_KR = {
        "FINISHED": "[dim]종료[/dim]",
        "IN_PLAY": "[bold green]진행중[/bold green]",
        "PAUSED": "[yellow]휴식[/yellow]",
        "SCHEDULED": "[cyan]예정[/cyan]",
        "POSTPONED": "[red]연기[/red]",
        "CANCELLED": "[red]취소[/red]",
        "TIMED": "[cyan]예정[/cyan]",
    }

    for m in matches:
        if m.home_score is not None and m.away_score is not None:
            score = f"[bold]{m.home_score} - {m.away_score}[/bold]"
        else:
            score = "  vs  "
        status = STATUS_KR.get(m.status, m.status)
        table.add_row(m.date, m.home, score, m.away, status)
    console.print(table)


def player_panel(p: Player):
    content = (
        f"[bold]이름[/bold]: {p.name}\n"
        f"[bold]국적[/bold]: {p.nationality}\n"
        f"[bold]포지션[/bold]: {p.position}\n"
        f"[bold]생년월일[/bold]: {p.date_of_birth}\n"
        f"[bold]소속팀[/bold]: {p.team}"
    )
    console.print(Panel(content, title=f"[bold cyan]{p.name}[/bold cyan]", border_style="cyan"))


def team_panel(t: Team):
    content = (
        f"[bold]풀네임[/bold]: {t.name}\n"
        f"[bold]약칭[/bold]: {t.short_name}\n"
        f"[bold]창단[/bold]: {t.founded or '-'}\n"
        f"[bold]홈구장[/bold]: {t.venue}\n"
        f"[bold]감독[/bold]: {t.coach}"
    )
    console.print(Panel(content, title=f"[bold magenta]{t.name}[/bold magenta]", border_style="magenta"))
