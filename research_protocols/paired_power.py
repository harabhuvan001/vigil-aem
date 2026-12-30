"""Planning-only exact conditional-binomial two-sided paired test power.
No empirical data input. Unit: independent complete paired family, not a call.
"""
from scipy.stats import binom,binomtest
import numpy as np
import json,csv
from pathlib import Path
def crit(n,alpha=.05):
    d=np.arange(n+1)
    k=binom.ppf(alpha/2,d,.5).astype(int)
    return k-(binom.cdf(k,d,.5)>alpha/2)
def power(n,discordance,delta,alpha=.05):
    if not (0<discordance<=1 and abs(delta)<=discordance and 0<alpha<1):raise ValueError("invalid planning scenario")
    d=np.arange(n+1);k=crit(n,alpha);q=.5+delta/(2*discordance)
    # Symmetric conditional null exact rejection at low/high binomial tails.
    two=binom.cdf(k,d,q)+binom.sf(d-k-1,d,q)
    return float(np.dot(binom.pmf(d,n,discordance),two))
def grid():
    for d in (.10,.20,.35,.50):
        for delta in (.05,.10):
            if delta<d:
                p={str(n):power(n,d,delta) for n in (50,100,200,500,1000)}
                target=next((n for n in range(25,1001,5) if power(n,d,delta)>=.8),None)
                yield dict(discordance=d,absolute_difference=delta,alpha=.05,minimum_grid_pairs_for_80pct=target,power=p)
def tests():
    for n in (1,2,10,25,50):
        k=crit(n)
        for d in range(1,n+1):
            for x in range(d+1):
                reject=(x<=k[d] or x>=d-k[d])
                assert reject==(binomtest(x,d,.5).pvalue<=.05),(d,x,k[d])
        assert power(n,.3,0)<=.05000001
    assert power(500,.2,.1)>power(50,.2,.1)
if __name__=="__main__":
    tests();print(json.dumps(list(grid()),indent=2))
