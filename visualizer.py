import matplotlib.pyplot as plt
import matplotlib.font_manager as fm
import platform
from typing import List
from api.models import Standing, Match


def _set_korean_font():
    """OS별 한글 폰트 자동 설정"""
    system = platform.system()
    if system == "Windows":
        font = "Malgun Gothic"
    elif system == "Darwin":
        font = "AppleGothic"
    else:
        # Linux: 설치된 나눔 폰트 탐색
        candidates = [f.name for f in fm.fontManager.ttflist if "Nanum" in f.name]
        font = candidates[0] if candidates else "DejaVu Sans"
    plt.rcParams["font.family"] = font
    plt.rcParams["axes.unicode_minus"] = False


def chart_standings(standings: List[Standing], league_name: str):
    _set_korean_font()
    top = standings[:10]
    teams = [s.team for s in reversed(top)]
    points = [s.points for s in reversed(top)]
    wins = [s.won for s in reversed(top)]

    fig, ax = plt.subplots(figsize=(10, 6))
    bars = ax.barh(teams, points, color="#3b82f6", alpha=0.85, label="승점")
    ax.barh(teams, wins, color="#22c55e", alpha=0.6, label="승리 수")

    for bar, pt in zip(bars, points):
        ax.text(bar.get_width() + 0.3, bar.get_y() + bar.get_height() / 2,
                str(pt), va="center", fontweight="bold")

    ax.set_xlabel("수치")
    ax.set_title(f"{league_name} 순위표 (상위 10팀)", fontsize=14, fontweight="bold")
    ax.legend()
    ax.grid(axis="x", linestyle="--", alpha=0.4)
    plt.tight_layout()
    plt.show()


def chart_team_matches(matches: List[Match], team_name: str):
    _set_korean_font()
    finished = [m for m in matches if m.status == "FINISHED"][-10:]
    if not finished:
        print("완료된 경기 데이터가 없습니다.")
        return

    dates = [m.date[5:] for m in finished]  # MM-DD
    goals_for = []
    goals_against = []

    for m in finished:
        home_match = team_name.lower() in m.home.lower() or m.home.lower() in team_name.lower()
        away_match = team_name.lower() in m.away.lower() or m.away.lower() in team_name.lower()
        if home_match and not away_match:
            goals_for.append(m.home_score or 0)
            goals_against.append(m.away_score or 0)
        else:
            goals_for.append(m.away_score or 0)
            goals_against.append(m.home_score or 0)

    x = range(len(dates))
    fig, ax = plt.subplots(figsize=(11, 5))
    ax.bar([i - 0.2 for i in x], goals_for, width=0.4, label="득점", color="#22c55e", alpha=0.85)
    ax.bar([i + 0.2 for i in x], goals_against, width=0.4, label="실점", color="#ef4444", alpha=0.85)

    ax.set_xticks(list(x))
    ax.set_xticklabels(dates, rotation=45)
    ax.set_ylabel("골 수")
    ax.set_title(f"{team_name} 최근 경기 득점/실점", fontsize=14, fontweight="bold")
    ax.legend()
    ax.grid(axis="y", linestyle="--", alpha=0.4)
    plt.tight_layout()
    plt.show()
