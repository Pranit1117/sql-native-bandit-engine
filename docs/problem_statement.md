\# Problem Statement



Traditional A/B testing is slow, rigid, and inefficient.



\- Requires fixed traffic splits

\- Takes days or weeks to converge

\- Continues showing poor-performing variants

\- Cannot adapt to changing user behavior or context



In real-world systems (news headlines, notifications, ads),

we want the system to \*\*learn continuously\*\* and \*\*optimize in real time\*\*.



\### Objective



Build a system that:

\- Learns which headline performs best

\- Balances exploration vs exploitation

\- Adapts automatically as data arrives

\- Works without offline model retraining



\### Key Constraint



All learning logic should run \*\*inside the database (MySQL)\*\*,

with the frontend acting as a thin visualization layer.



This project solves the problem using a \*\*SQL-native contextual multi-armed bandit\*\* approach.



