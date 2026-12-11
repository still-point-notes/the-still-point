# Sixth part: the turn between the two sides on whole swing ratios (rule: TURN-rule.md)
# Written out for release from the command that was first run inline; same sums.
h5=[];h50=[]
for n in range(2,73):
    a=n**(n/(n-1)); b=n**(1/(n-1)); g=(180*(a-b))%360
    d=min(g%30,30-g%30)
    if d<0.5: h50.append((n,round(a,4),round(g,3)))
    if d<0.05: h5.append((n,round(a,4),round(g,3)))
print("within 0.05:",h5); print("within 0.5:",h50)
