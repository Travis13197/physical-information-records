"""Independent integer support check for the planning example (four bits, at most three messages).
The first cell contains word zero. The second contains the first remaining word when there is one.
The powerset and weight sums are built incrementally without truth-table assignments or a convex hull.
"""
from math import lcm


def support():
    length=16
    all_words=(1<<length)-1
    scale=lcm(*range(1,length+1))
    signs=[tuple(1 if word&(1<<i) else -1 for i in range(4)) for word in range(length)]
    sums=[(0,0,0,0)]*(all_words+1)
    absolute=[0]*(all_words+1)
    square=[0]*(all_words+1)
    for cell in range(1,all_words+1):
        low=cell&-cell
        bal=tuple(s+t for s,t in zip(sums[cell^low],signs[low.bit_length()-1]))
        sums[cell]=bal
        absolute[cell]=sum(abs(x) for x in bal)
        square[cell]=sum(x*x for x in bal)*(scale//cell.bit_count())
    max_a=max_c=max_support=0
    total=0
    for first in range(1,all_words+1,2):
        rem=all_words^first
        fixed=rem&-rem
        movable=rem^fixed
        sub=movable
        while True:
            second=fixed|sub;third=movable^sub
            c=absolute[first]+absolute[second]+absolute[third]
            a=square[first]+square[second]+square[third]
            max_c=max(max_c,c);max_a=max(max_a,a)
            max_support=max(max_support,664*scale*c+2240*a)
            total+=1
            if not sub: break
            sub=(sub-1)&movable
    assert (total,max_c,max_a,max_support)==(7174454,32,24*scale,1089*64*scale)
    print('Independent subset scan: 7,174,454 partitions. Tight supports: C<=1/2, A<=3/8, 664*C+2240*A<=1089.')


if __name__=='__main__': support()
