from fractions import Fraction as F
import json
n=2; g=[F(15),F(17)]; d=F(1,2);m=[2,1];r=F(197,50)
C=[[F(1,2)*(d/(d*d+(x-y)**2)+d/(d*d+(x+y)**2))for y in g]for x in g]
S=[[F(1,2)*(d/(d*d+(x-y)**2)-d/(d*d+(x+y)**2))for y in g]for x in g]
CS=[[F(1,2)*((x+y)/(d*d+(x+y)**2)-(x-y)/(d*d+(x-y)**2))for y in g]for x in g]
G=[C[i]+CS[i]for i in range(n)]+[[CS[j][i]for j in range(n)]+S[i]for i in range(n)]
A=[4,2,-4,-2]
GAG=[[sum(G[i][k]*A[k]*G[k][j]for k in range(4))for j in range(4)]for i in range(4)]
def det(A):
 B=[x[:]for x in A];v=F(1)
 for j in range(len(B)):
  p=next((i for i in range(j,len(B))if B[i][j]),None)
  if p is None:return F(0)
  if p!=j:B[p],B[j]=B[j],B[p];v=-v
  t=B[j][j];v*=t
  for i in range(j+1,len(B)):
   f=B[i][j]/t
   for k in range(j+1,len(B)):B[i][k]-=f*B[j][k]
 return v
up=[[r*G[i][j]-GAG[i][j]for j in range(4)]for i in range(4)]
lo=[[r*G[i][j]+GAG[i][j]for j in range(4)]for i in range(4)]
vals=[det([row[:k]for row in up[:k]])for k in range(1,5)]+[det(lo)]
for x in vals:print(str(x),float(x))
report={'delta':'1/4','gamma':['15','17'],'multiplicities':[2,1],'threshold':str(r),'gram':[[str(x)for x in row]for row in G],'upper_leading_minors':[str(x)for x in vals[:4]],'lower_determinant':str(vals[4])}
open('research-audit_two/positive-weight-hankel-certificate.json','w').write(json.dumps(report,ensure_ascii=False,indent=2)+'\n')
