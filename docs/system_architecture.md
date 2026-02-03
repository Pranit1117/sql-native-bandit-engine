\# System Architecture



\## High-Level Overview



The system follows a \*\*database-centric intelligence architecture\*\*.





\## Components



\### 1. Streamlit Frontend

\- Displays metrics (CTR, regret, confidence)

\- Sends read/write queries

\- Does NOT perform learning logic

\- Acts as a visualization + control layer



\### 2. MySQL (Core Intelligence Layer)

\- Stores headlines

\- Maintains Bayesian bandit parameters (alpha, beta)

\- Performs Thompson Sampling

\- Tracks regret and time-decay

\- Supports contextual decisions (morning, evening, device, etc.)



\### 3. Tables

\- `headlines`

\- `bandit\_params`

\- `impressions\_log`

\- `bandit\_config`



\## Design Philosophy



\- \*\*Thin frontend\*\*

\- \*\*Thick database\*\*

\- Learning logic is colocated with data

\- No external ML service required



