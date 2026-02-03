\# Algorithm Overview



\## Core Algorithm

This system uses \*\*Contextual Thompson Sampling\*\*, a Bayesian

multi-armed bandit algorithm.



Each headline is modeled as a Bernoulli distribution with:

\- α (successes)

\- β (failures)



\## Decision Rule



For each request:

1\. Compute posterior mean:  

&nbsp;  mean = α / (α + β)



2\. Compute uncertainty:

&nbsp;  sqrt((αβ) / ((α+β)²(α+β+1)))



3\. Apply adaptive exploration:

&nbsp;  epsilon = max(min\_epsilon, base\_epsilon / sqrt(α + β))



4\. Sample score:

&nbsp;  score = mean + epsilon × uncertainty × random noise



5\. Select headline with highest score



\## Learning



\- Every impression is logged

\- Clicks update α and β

\- Time-decay reduces impact of old data

\- Regret is tracked per decision



\## Why This Beats A/B Testing



| A/B Testing | Bandit Engine |

|------------|---------------|

| Static | Adaptive |

| Slow | Real-time |

| Wasteful | Efficient |

| Manual | Autonomous |



