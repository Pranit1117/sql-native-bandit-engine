# 🧠 SQL-Native Bandit Recommendation Engine

> Real-time reinforcement learning that lives entirely inside your database

## What is this?

Ever wonder how Netflix decides which thumbnail to show you? Or how news sites pick headlines? They usually run A/B tests that take weeks to conclude. This project takes a different approach: **the database learns and adapts in real-time** using a technique called multi-armed bandits.

Think of it like this: instead of flipping a coin 10,000 times to see which side lands more (A/B testing), you start noticing patterns after just a few flips and adjust your strategy on the fly (bandits).

## Why this matters

Traditional A/B testing has a problem:
- 📆 Takes 10-15 days to get results
- 🐌 Half your users see the worse option during the test
- 💤 Models train offline, then get deployed

**This project is different:**
- ✨ Learns from every single interaction immediately
- 🎯 Continuously improves which content gets shown
- 🔥 All the "smarts" live in SQL — no Python ML frameworks needed

The database doesn't just store data. **It thinks.**

## What's inside

### Core Features

**🎰 Bayesian Multi-Armed Bandits**  
Uses Thompson Sampling to balance exploration (trying new things) vs exploitation (showing what works)

**🎯 Contextual Learning**  
Learns different preferences for different situations:
- Morning vs evening readers
- Mobile vs desktop users
- Global patterns across all users

**⏰ Time-Decay Learning**  
Yesterday's clicks matter less than today's — the system adapts to changing preferences

**📉 Regret Tracking**  
Measures how much better it could have done (a key metric in bandit algorithms)

**🖥️ Simple Streamlit UI**  
Clean interface to see the learning happen in real-time

## How it works

```
1. User visits → System picks a headline using Thompson Sampling
2. User clicks (or doesn't) → Impression logged
3. Click/no-click updates the belief about that headline
4. Time-decay applied → Recent data weighted more heavily
5. Regret calculated → System measures its own performance
6. Next decision is smarter → Repeat
```

Every interaction makes the next recommendation better.

## Architecture

```
Streamlit UI
     ↓
  MySQL Database
  (Learning Engine + Decision Engine)
```

The magic happens in SQL. Streamlit is just the window to watch it work.

### Database Schema

**`headlines`** — The content options to choose from  
**`bandit_params`** — Alpha & beta values (Bayesian belief about each headline)  
**`impressions_log`** — Every show/click recorded with decay and regret  
**`bandit_config`** — System settings and context definitions

## Get it running

### Prerequisites
- Python 3.8+
- MySQL installed locally

### Installation

```bash
# Install dependencies
pip install -r requirements.txt

# Start the app
streamlit run app.py
```

The app will guide you through connecting to your MySQL database.

## What this project demonstrates

This isn't just a toy example. It shows:

✅ **Advanced SQL skills** — Stored procedures, window functions, Bayesian updates  
✅ **Real-time ML thinking** — Systems that learn continuously, not in batches  
✅ **Production-ready design** — Time-decay, regret tracking, contextual learning  
✅ **Engineering over frameworks** — Built from first principles using SQL

## The philosophy

> "A/B testing asks: *What wins eventually?*  
> Bandits ask: *What should I show right now?*"

This project answers the second question — and it does it in SQL.

Traditional machine learning happens in notebooks, gets exported to models, then deployed. This approach is different: **the database is the model**. Every query both learns and predicts.

## Possible extensions

Want to take this further? Here are some ideas:

- Add more contextual features (time of day, user history, device type)
- Implement epsilon-greedy as an alternative to Thompson Sampling
- Build a dashboard showing regret over time
- Scale to thousands of content variants
- A/B test the bandit against traditional A/B testing (meta!)

## Author

**Pranit Mehta**  
BSc Data Science

Questions? Ideas? Found this useful? Let me know!

---

*Built with curiosity, SQL, and a belief that databases can be smarter than we think.*
