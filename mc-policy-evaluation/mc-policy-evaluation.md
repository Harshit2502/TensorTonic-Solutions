## What a state value estimates

A policy determines how an agent chooses actions. Its **state value** estimates how much discounted reward the agent can expect from a particular state if it keeps following that policy. Monte Carlo evaluation uses complete episodes as observations of that future reward.

Each pair here records the state and the reward earned on the step leaving it. The **return** includes that reward and all later rewards in the same episode. The discount factor $\gamma$ controls how much the later steps matter.

$$
G_t = r_t + \gamma G_{t+1}
$$

After the episode ends, there are no more rewards. With $\gamma=0$ only the immediate reward counts. With $\gamma=1$ every remaining reward counts equally.

## A state visited twice

Imagine an episode that visits A, then B, then A again. The rewards are 2, 4 and 8, with a discount factor of one half.

* The final visit to A earns 8.
* At B, the return is $4 + 0.5(8) = 8$.
* At the first visit to A, the return is $2 + 0.5(8) = 6$.

**First-visit evaluation** gives A one observation of 6 from this episode. The last reward still contributes to that 6. Counting the later visit as another observation would give extra weight to episodes that revisit A.

## Averaging across episodes

Suppose the next episode never visits A, and a third episode has a first-visit return of 10 for A. The estimate for A is $(6+10)/2=8$. Only two episodes provided evidence about A.

A state that never appears has no observations. Its output stays zero by convention, even though its true value is unknown.