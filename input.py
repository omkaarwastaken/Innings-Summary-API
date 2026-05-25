from schemas import BallInput

match_data = {
    "score": 0,
    "wickets": 0,
    "balls": 0,
    "batters": {},
    "bowlers": {},
    "recent_balls": []
}

def update_match_summary(ball: BallInput):

    match_data["score"] += ball.runs
    match_data["balls"] += 1

    if ball.wicket:
        match_data["wickets"] += 1

    if ball.batter_name not in match_data["batters"]:
        match_data["batters"][ball.batter_name] = {
            "runs": 0,
            "balls": 0
        }

    match_data["batters"][ball.batter_name]["runs"] += ball.runs
    match_data["batters"][ball.batter_name]["balls"] += 1

    if ball.bowler_name not in match_data["bowlers"]:
        match_data["bowlers"][ball.bowler_name] = {
            "runs_conceded": 0,
            "balls_bowled": 0,
            "wickets": 0
        }

    match_data["bowlers"][ball.bowler_name]["runs_conceded"] += ball.runs
    match_data["bowlers"][ball.bowler_name]["balls_bowled"] += 1

    if ball.wicket:
        match_data["bowlers"][ball.bowler_name]["wickets"] += 1

    match_data["recent_balls"].append({
        "batter": ball.batter_name,
        "bowler": ball.bowler_name,
        "runs": ball.runs,
        "wicket": ball.wicket
    })

def get_innings_summary():

    return {
        "score": match_data["score"],
        "wickets": match_data["wickets"],
        "balls": match_data["balls"],
        "batters": match_data["batters"],
        "bowlers": match_data["bowlers"],
        "recent_balls": match_data["recent_balls"]
    }