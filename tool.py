# Created and owned by Shoukhin.
"""Analyze missing positions without enumerating the sequence space."""
import argparse,json
from fractions import Fraction
def uint(x):
    if type(x) is not int or not 0<=x<=2**63-1:raise ValueError("invalid sequence number")
    return x
def audit(d):
    if not isinstance(d,dict):raise ValueError("object required")
    a=uint(d.get("first"));b=uint(d.get("last"));v=d.get("received")
    if b<a or not isinstance(v,list) or len(v)>200000:raise ValueError("invalid observation window")
    received=[uint(x) for x in v]
    if len(set(received))!=len(received) or any(x<a or x>b for x in received):raise ValueError("duplicate or out-of-range receipt")
    previous=a-1;ranges=[]
    for x in sorted(received)+[b+1]:
        if x-previous>1:ranges.append([previous+1,x-1])
        previous=x
    expected=b-a+1;lost=expected-len(received);q=Fraction(lost,expected)
    return {"expected":expected,"received":len(received),"lost":lost,
            "loss_fraction":{"numerator":q.numerator,"denominator":q.denominator},
            "burst_count":len(ranges),"longest_burst":max((z-y+1 for y,z in ranges),default=0),"missing_ranges":ranges}
def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument("file");a=p.parse_args()
    try:
        with open(a.file,encoding="utf-8") as f:r=audit(json.load(f))
        print(json.dumps(r,indent=2))
    except (OSError,ValueError):p.error("invalid sequence observations")
if __name__=="__main__":main()
