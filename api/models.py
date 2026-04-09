from dataclasses import dataclass, field
from typing import Optional, List


@dataclass
class Standing:
    position: int
    team: str
    played: int
    won: int
    draw: int
    lost: int
    gf: int
    ga: int
    gd: int
    points: int

    @staticmethod
    def from_dict(d: dict) -> "Standing":
        return Standing(
            position=d["position"],
            team=d["team"]["name"],
            played=d["playedGames"],
            won=d["won"],
            draw=d["draw"],
            lost=d["lost"],
            gf=d["goalsFor"],
            ga=d["goalsAgainst"],
            gd=d["goalDifference"],
            points=d["points"],
        )


@dataclass
class Match:
    home: str
    away: str
    home_score: Optional[int]
    away_score: Optional[int]
    status: str
    date: str
    competition: str = ""
    minute: Optional[str] = None

    @staticmethod
    def from_dict(d: dict) -> "Match":
        ft = d.get("score", {}).get("fullTime", {})
        return Match(
            home=d["homeTeam"]["name"],
            away=d["awayTeam"]["name"],
            home_score=ft.get("home"),
            away_score=ft.get("away"),
            status=d.get("status", ""),
            date=d.get("utcDate", "")[:10],
            competition=d.get("competition", {}).get("name", ""),
            minute=d.get("minute"),
        )


@dataclass
class Player:
    name: str
    nationality: str
    position: str
    date_of_birth: str
    team: str

    @staticmethod
    def from_dict(d: dict) -> "Player":
        return Player(
            name=d.get("name", "-"),
            nationality=d.get("nationality", "-"),
            position=d.get("position", "-"),
            date_of_birth=d.get("dateOfBirth", "-")[:10] if d.get("dateOfBirth") else "-",
            team=d.get("currentTeam", {}).get("name", "-") if d.get("currentTeam") else "-",
        )


@dataclass
class Team:
    name: str
    short_name: str
    founded: Optional[int]
    venue: str
    coach: str

    @staticmethod
    def from_dict(d: dict) -> "Team":
        coach = d.get("coach", {})
        return Team(
            name=d.get("name", "-"),
            short_name=d.get("shortName", "-"),
            founded=d.get("founded"),
            venue=d.get("venue", "-"),
            coach=coach.get("name", "-") if coach else "-",
        )
