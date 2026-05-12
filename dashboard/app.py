import streamlit as st
import requests

st.title("🏏 IPL Match Predictor")

# Teams
teams = {
    "MI": 0,
    "CSK": 1,
    "RCB": 2,
    "KKR": 3,
    "RR": 4,
    "SRH": 5,
    "DC": 6,
    "GT": 7,
    "LSG": 8,
    "PBKS": 9
}

# Venues
venues = {
    "Wankhede (MI)": 0,
    "Chepauk (CSK)": 1,
    "Chinnaswamy (RCB)": 2,
    "Eden Gardens (KKR)": 3,
    "Jaipur (RR)": 4,
    "Hyderabad (SRH)": 5,
    "Delhi (DC)": 6,
    "Ahmedabad (GT)": 7,
    "Lucknow (LSG)": 8,
    "Mohali (PBKS)": 9
}

team_names = list(teams.keys())
venue_names = list(venues.keys())

# ✅ Team 1 selection
team1 = st.selectbox("Team 1", team_names)

# ✅ Team 2 options exclude team1
team2_options = [team for team in team_names if team != team1]
team2 = st.selectbox("Team 2", team2_options)

# ✅ Toss only between selected teams
toss_options = [team1, team2]
toss = st.selectbox("Toss Winner", toss_options)

# Venue
venue = st.selectbox("Venue", venue_names)

# Strength sliders
t1s = st.slider("Team1 Strength", 70, 100)
t2s = st.slider("Team2 Strength", 70, 100)

if st.button("Predict Winner"):
    res = requests.post(
        "http://127.0.0.1:8000/predict",
        json={
            "team1": teams[team1],
            "team2": teams[team2],
            "toss_winner": teams[toss],
            "venue": venues[venue],
            "team1_strength": t1s,
            "team2_strength": t2s
        }
    )

    if "winner" in res.json():
        winner_code = res.json()["winner"]
        winner_team = list(teams.keys())[list(teams.values()).index(winner_code)]
        st.success(f"🏆 Predicted Winner: {winner_team}")
    else:
        st.error(res.json())