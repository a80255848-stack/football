import sys
import os

# 프로젝트 루트를 sys.path에 추가
sys.path.insert(0, os.path.dirname(__file__))

import click
from rich.console import Console
from rich.panel import Panel

from commands.standings import standings
from commands.matches import matches
from commands.player import player
from commands.team import team

console = Console()

BANNER = (
    "[bold cyan]\n"
    "  ____  _____  ____  ____  ____  ____\n"
    r" / ___||  ___||  _ \|  _ \| ___||  _ \\" + "\n"
    r" \___ \| |_   | |_) | |_) |  _|  | |_) |" + "\n"
    r"  ___) ||  _|  |  __/|  __/| |___ |  _ <" + "\n"
    r" |____/ |_|    |_|   |_|   |_____||_| \_\\" + "\n"
    "[/bold cyan]\n"
    "[dim]football-data.org API 기반 CLI 축구 분석기[/dim]\n"
)


@click.group()
@click.version_option("1.0.0", prog_name="축구 분석기")
def cli():
    """
    \b
    축구 분석기 - CLI 기반 실시간 축구 데이터 도구
    
    \b
    리그 코드:  pl(프리미어리그)  pd(라리가)  bl1(분데스리가)
                sa(세리에A)  fl1(리그앙)  cl(챔피언스리그)
    
    \b
    빠른 시작:
      python main.py standings show pl
      python main.py matches show pl --live
      python main.py team info Liverpool
      python main.py standings chart pl
    """
    pass


cli.add_command(standings)
cli.add_command(matches)
cli.add_command(player)
cli.add_command(team)


@cli.command()
def setup():
    """API 키 설정 방법을 안내합니다."""
    console.print(Panel(
        "[bold]1단계[/bold]: 무료 API 키 발급\n"
        "   https://www.football-data.org/client/register\n\n"
        "[bold]2단계[/bold]: 프로젝트 폴더에 .env 파일 생성\n"
        "   [dim](아래 내용을 복사해서 저장)[/dim]\n\n"
        "   [green]FOOTBALL_DATA_API_KEY=여기에_발급받은_키_입력[/green]\n\n"
        "[bold]3단계[/bold]: 의존성 설치\n"
        "   [cyan]pip install -r requirements.txt[/cyan]\n\n"
        "[bold]4단계[/bold]: 실행\n"
        "   [cyan]python main.py standings show pl[/cyan]",
        title="[bold yellow]초기 설정 가이드[/bold yellow]",
        border_style="yellow",
    ))


if __name__ == "__main__":
    console.print(BANNER)
    cli()
