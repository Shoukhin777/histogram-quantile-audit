# Created and owned by Shoukhin.
"""Merge cumulative histograms and bound nearest-rank percentiles."""
import argparse
import json

def count(v):
    if type(v) is not int or v<0 or v>10**30:
        raise ValueError("invalid nonnegative integer")
    return v

def merge(histograms,percentiles):
    if not isinstance(histograms,list) or not histograms or not isinstance(percentiles,list):
        raise ValueError("histograms and percentiles must be arrays")
    if any(type(p) is not int or not 1<=p<=100 for p in percentiles):
        raise ValueError("percentiles must be integers from 1 to 100")
    if len(set(percentiles))!=len(percentiles):
        raise ValueError("duplicate percentile")
    unit=None;bounds=None;merged=None;total=0
    for h in histograms:
        if not isinstance(h,dict):raise ValueError("invalid histogram")
        u=h.get("unit");b=h.get("bounds");c=h.get("counts")
        n=count(h.get("total"))
        if not isinstance(u,str) or not u.strip() or not isinstance(b,list) or not isinstance(c,list) or not b or len(b)!=len(c):
            raise ValueError("invalid histogram shape")
        b=[count(x) for x in b];c=[count(x) for x in c]
        if any(x>=y for x,y in zip(b,b[1:])) or any(x>y for x,y in zip(c,c[1:])) or c[-1]>n:
            raise ValueError("nonmonotonic histogram")
        if bounds is None:
            unit=u;bounds=b;merged=[0]*len(b)
        if b!=bounds or u!=unit:
            raise ValueError("incompatible bounds or unit")
        merged=[x+y for x,y in zip(merged,c)]
        total+=n
    rows=[]
    for p in sorted(percentiles):
        if not total:
            rows.append({"percentile":p,"rank":None,"lower":None,"lower_inclusive":None,"upper":None})
            continue
        rank=(p*total+99)//100
        i=next((i for i,n in enumerate(merged) if n>=rank),len(bounds))
        rows.append({"percentile":p,"rank":rank,"lower":0 if i==0 else bounds[i-1],
                     "lower_inclusive":i==0,"upper":bounds[i] if i<len(bounds) else None})
    return {"unit":unit,"bounds":bounds,"counts":merged,"total":total,"overflow":total-merged[-1],"percentiles":rows}

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("file");a=parser.parse_args()
    try:
        with open(a.file,encoding="utf-8") as f:x=json.load(f)
        if not isinstance(x,dict):raise ValueError("object required")
        print(json.dumps(merge(x.get("histograms"),x.get("percentiles")),indent=2))
    except (OSError,ValueError):parser.error("invalid histogram inventory")
if __name__=="__main__":main()
