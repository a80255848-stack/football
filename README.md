# 축구 분석기

football-data.org API를 활용한 Python 기반 CLI 축구 분석 도구입니다.  
터미널에서 실시간 순위표, 경기 결과, 팀/선수 정보를 조회하고 데이터를 시각화할 수 있습니다.

---

## 기능

| 명령어 | 설명 |
|--------|------|
| `standings show <리그>` | 리그 순위표 (rich 테이블) |
| `standings chart <리그>` | 순위별 승점 막대 차트 |
| `matches show <리그>` | 경기 결과 / 예정 경기 목록 |
| `matches show <리그> --live` | 진행 중인 경기만 표시 |
| `team info <팀명>` | 팀 정보 + 최근 5경기 |
| `team chart <팀명>` | 최근 득점/실점 막대 차트 |
| `player info <선수명>` | 선수 기본 정보 조회 |
| `player matches <선수ID>` | 선수 최근 경기 기록 |
| `setup` | API 키 설정 방법 안내 |

---

## 설치

### 1. 의존성 설치

```bash
pip install -r requirements.txt
```

### 2. API 키 발급 (무료)

[football-data.org](https://www.football-data.org/client/register) 에서 무료 회원가입 후 API 키를 발급받으세요.

> 무료 플랜 제한: 10 req/min, 주요 6개 리그 제공

### 3. .env 파일 생성

프로젝트 폴더에 `.env` 파일을 만들고 아래 내용을 입력하세요:

```
FOOTBALL_DATA_API_KEY=여기에_발급받은_키_입력
```

---

## 사용법

```bash
python main.py [명령어] [옵션]
```

### 순위표

```bash
# 프리미어리그 순위표 (테이블)
python main.py standings show pl

# 라리가 순위표 (차트)
python main.py standings chart pd
```

### 경기 결과

```bash
# 분데스리가 최근 경기 (기본 10경기)
python main.py matches show bl1

# 챔피언스리그 진행 중 경기
python main.py matches show cl --live

# 세리에A 예정 경기 20경기
python main.py matches show sa --status SCHEDULED --limit 20
```

### 팀 분석

```bash
python main.py team info Liverpool
python main.py team info "Manchester City"
python main.py team chart Arsenal
python main.py team chart Barcelona
```

### 선수 정보

```bash
# 이름으로 선수 검색 (영문)
python main.py player info Salah
python main.py player info Mbappe

# 선수 ID로 최근 경기 조회
python main.py player matches 44
```

---

## 지원 리그 코드

| 코드 | 리그 | 별칭 |
|------|------|------|
| `pl` | 프리미어리그 (잉글랜드) | `premier`, `epl`, `england`, `프리미어` |
| `pd` | 라리가 (스페인) | `laliga`, `spain`, `라리가` |
| `bl1` | 분데스리가 (독일) | `bundesliga`, `germany`, `분데스` |
| `sa` | 세리에A (이탈리아) | `seriea`, `italy`, `세리에` |
| `fl1` | 리그앙 (프랑스) | `ligue1`, `france`, `리그앙` |
| `cl` | UEFA 챔피언스리그 | `champions`, `ucl`, `챔피언스` |

---

## 프로젝트 구조

```
축구/
├── main.py              # CLI 진입점
├── config.py            # API 키, 리그 코드 설정
├── display.py           # rich 테이블/패널 출력
├── visualizer.py        # matplotlib 차트 생성
├── requirements.txt
├── api/
│   ├── client.py        # HTTP 요청 + TTL 5분 캐싱
│   └── models.py        # 데이터 모델 (Standing, Match, Player, Team)
├── commands/
│   ├── standings.py     # 순위표 명령어
│   ├── matches.py       # 경기 명령어
│   ├── player.py        # 선수 명령어
│   └── team.py          # 팀 명령어
└── utils/
    └── league.py        # 공통 리그 코드 변환 유틸리티
```

---

## 캐싱

API 응답은 `.cache/` 폴더에 5분간 캐싱됩니다.  
최신 데이터가 필요하면 해당 폴더를 삭제하거나 `--no-cache` 옵션을 사용하세요 (향후 지원 예정).

---

## 요구사항

- Python 3.8+
- 인터넷 연결
- football-data.org 무료 API 키
