"""Exact finite certificate for the symmetric four-bit, three-message planning case.
The seed permits permutations of coordinates and independent sign masks as in SI S2.
No solver is needed. Numerators are integers throughout the exhaustive pass.
"""
from fractions import Fraction
from math import lcm
from pathlib import Path
import argparse
import json
import numpy as np

WORDS=16
AXES=4
SCALE=lcm(*range(1,WORDS+1))

def subset_moments():
    ids=np.arange(1<<WORDS,dtype=np.int64)
    positive=np.array([(ids>>i)&1 for i in range(WORDS)],dtype=np.int16)
    sizes=positive.sum(axis=0)
    signs=np.array([[2*((i>>j)&1)-1 for i in range(WORDS)] for j in range(AXES)],dtype=np.int16)
    balances=(signs@positive).astype(np.int64)
    abs_sum=np.abs(balances).sum(axis=0)
    square_sum=(balances**2).sum(axis=0)*(SCALE//np.maximum(1,sizes))
    return abs_sum,square_sum


def scan():
    abs_sum,square_sum=subset_moments()
    # Fixed first word in block 0. Canonical block 1 precedes block 2, modulo relabelling.
    # Bit patterns use little-endian order within a source word (bit i has weight 2**i).
    best={}; total=0; allmask=(1<<WORDS)-1
    for start in range(0,3**(WORDS-1),125000):
        ids=np.arange(start,min(start+125000,3**(WORDS-1)),dtype=np.int64)
        b=np.zeros_like(ids); c=np.zeros_like(ids)
        for index in range(1,WORDS):
            digit=ids%3; ids//=3
            b+=(digit==1).astype(np.int64)<<index
            c+=(digit==2).astype(np.int64)<<index
        accepted=(c==0)|((b!=0)&((b&-b)<(c&-c)))
        b=b[accepted];c=c[accepted];a=allmask^b^c
        total+=len(a)
        c_num=abs_sum[a]+abs_sum[b]+abs_sum[c]
        a_num=square_sum[a]+square_sum[b]+square_sum[c]
        for x in np.unique(c_num):
            indices=np.flatnonzero(c_num==x)
            i=indices[a_num[indices].argmax()];curr=int(a_num[i]);key=int(x)
            if key not in best or curr>best[key][0]:
                best[key]=(curr,tuple(map(int,(a[i],b[i],c[i]))))
    return total,best


def certificate():
    total,best=scan()
    assert total==(3**16-3*2**16+3)//6+2**15
    points=[(Fraction(x,64),Fraction(y,64*SCALE),parts) for x,(y,parts) in sorted(best.items())]
    hull=[]
    for x,y,parts in points:
        while len(hull)>=2:
            (a,b,_),(c,d,_)=hull[-2:]
            if (d-b)*(x-c)>(y-d)*(c-a): break
            hull.pop()
        hull.append((x,y,parts))
    maximum=max(y for x,y,parts in hull)
    begin=max(i for i,(_,y,_) in enumerate(hull) if y==maximum)
    hull=hull[begin:]
    edges=[]
    for (x,y,_),(xx,yy,_) in zip(hull,hull[1:]):
        slope=(yy-y)/(xx-x); intercept=y-slope*x
        assert all(p_y<=slope*p_x+intercept for p_x,p_y,_ in points)
        edges.append({'slope':str(slope),'intercept':str(intercept)})
    vertices=[]
    for x,y,part in hull:
        # Independent cell-level re-evaluation of each winning partition using signed words.
        blocks=[[word for word in range(16) if mask&(1<<word)] for mask in part if mask]
        assert sorted(i for b in blocks for i in b)==list(range(16))
        moments=[]
        for j in range(4):
            imbalance=[sum((1 if word&(1<<j) else -1) for word in block) for block in blocks]
            moments.append((Fraction(sum(map(abs,imbalance)),16),sum(Fraction(t*t,16*len(b)) for t,b in zip(imbalance,blocks))))
        assert sum(v[0] for v in moments)/4==x and sum(v[1] for v in moments)/4==y
        vertices.append({'C':str(x),'A':str(y),'partition_hex':list(map(hex,part)),'cells':[list(map(lambda k:format(k,'04b'),block)) for block in blocks]})
    return {'n':4,'m':3,'preparations':16,'partitions_including_smaller_alphabets':total,
            'symmetric_visibility':True,'vertices':vertices,'upper_supporting_lines':edges,
            'constant_forecast_upper_support':str(maximum),'largest_symmetric_sampling_amplitude':str(hull[-1][0]),
            'method':'Compute the largest A at each integral 64*C, then its upper concave hull. Public permutations symmetrise each coordinate. Sign masks provide the cellwise sampling law.'}


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__);parser.add_argument('--json',type=Path);args=parser.parse_args()
    out=certificate();dump=json.dumps(out,ensure_ascii=False,indent=2);print(dump)
    if args.json: args.json.write_text(dump+'\n',encoding='utf-8')
