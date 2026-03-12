import streamlit as st
import random
from datetime import date
import requests

st.set_page_config(page_title="Poker Daily Study", page_icon="♠")

# 365 poker study topics
topics = [
"3bet pots out of position",
"BTN vs BB cbet strategy",
"check raising turns",
"donk betting flops",
"delayed cbet strategy",
"river bluff frequency",
"overbet strategy",
"ICM pressure spots",
"defending big blind vs button",
"thin value betting rivers",
"double barreling scare cards",
"range advantage boards",
"paired board strategy",
"wet vs dry flop adjustments",
"turn probe betting",
"check calling ranges",
"blocker based bluffing",
"triple barrel bluff spots",
"bet sizing theory",
"exploitative adjustments vs loose players"
]

# motivational quotes
quotes = [
"Poker is a skill game pretending to be a luck game.",
"Discipline is the edge most players don't have.",
"The best players study more than they play.",
"Short term luck, long term skill.",
"Great players think in ranges, not hands.",
"Poker rewards patience and punishes ego.",
"Your biggest edge is studying more than your opponents.",
"Master the boring fundamentals."
]

# daily poker quiz
quizzes = [
{
"question":"BTN vs BB – Flop T84 rainbow. BB checks. BTN c-bets small. What is a good BB strategy?",
"options":["Check call wide","Check raise 100%","Fold everything"],
"answer":"Check call wide"
},
{
"question":"You 3bet from SB vs BTN. Flop K72 rainbow. Best strategy?",
"options":["Range cbet small","Check range","Overbet"],
"answer":"Range cbet small"
},
{
"question":"River bluffing frequency should mainly depend on?",
"options":["Pot size","Blockers","Stack size"],
"answer":"Blockers"
}
]

# determine today's content
today = date.today().toordinal()
random.seed(today)

topic = random.choice(topics)
quote = random.choice(quotes)
quiz = random.choice(quizzes)

st.title("♠ Poker Daily Study")

st.header("Today's Study Topic")
st.success(topic)

st.write("Spend 10–15 minutes reviewing solver outputs or hands related to this concept.")

st.divider()

st.header("Daily Poker Quiz")

st.write(quiz["question"])

choice = st.radio("Choose your answer:", quiz["options"])

if st.button("Submit Answer"):
    if choice == quiz["answer"]:
        st.success("Correct! Good poker thinking.")
    else:
        st.error("Not quite. Study this spot today.")

st.divider()

st.header("Latest Poker Discussions (24h)")

try:
    url = "https://www.reddit.com/r/poker/top.json?t=day&limit=5"
    headers = {"User-Agent": "poker-study-app"}
    response = requests.get(url, headers=headers).json()

    for post in response["data"]["children"]:
        title = post["data"]["title"]
        link = "https://reddit.com" + post["data"]["permalink"]
        st.write(f"• [{title}]({link})")

except:
    st.write("Unable to fetch poker discussions right now.")

st.divider()

st.header("Quote of the Day")
st.info(quote)

st.divider()

st.write("Come back tomorrow for a new topic and quiz.")