#include <cmath>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <vector>
#include <string>

// Real parity blocks of A_n=I-K_n and the exact sigma derivative.
// The coefficient recurrence comes from EG (8.8), with symmetry at j=n.
int main(int argc,char**argv){
  if(argc!=5){std::cerr<<"usage: gram N sigma M prefix\n";return 1;}
  int N=std::stoi(argv[1]), M=std::stoi(argv[3]);
  double s=std::stod(argv[2]); std::string prefix=argv[4];
  int ne=N/2+1,no=(N+1)/2;
  std::vector<double>Ae(ne*ne,0),Ao(no*no,0),Be(ne*ne,0),Bo(no*no,0);
  const double w=std::log(2.0),q=std::exp(-s*w),r=q*q,c=(1-r)/(1+r),cp=4*w*r/((1+r)*(1+r));
  std::vector<double>b(N+1,1),dlogb(N+1,0);
  for(int j=1;j<=N;++j){b[j]=b[j-1]*std::sqrt((s+j-1)/j);dlogb[j]=dlogb[j-1]+.5/(s+j-1);}
  for(int j=0;j<ne;++j){Ae[j*ne+j]=c;Be[j*ne+j]=cp;}
  for(int j=0;j<no;++j){Ao[j*no+j]=c;Bo[j*no+j]=cp;}
  for(int m=1;m<=M;++m){
    const double u=m*w,a=std::tanh(u),lc=std::log(std::cosh(u));
    const double fac=2*c*std::pow(q,m)*std::exp(-s*lc);
    const double dfac=(cp/c-m*w-lc);
    std::vector<double>t(N+1,0),dt(N+1,0);t[0]=1;
    for(int n=0;n<=N;++n){
      if(n>0){
        double oldprev=t[0],doldprev=dt[0];
        t[0]*=a;dt[0]*=a;
        for(int j=1;j<n;++j){
          double old=t[j],dold=dt[j];
          t[j]=a*old+oldprev-a*t[j-1];
          dt[j]=a*dold+doldprev-a*dt[j-1];
          oldprev=old;doldprev=dold;
        }
        const double v=(s+n-1)/n;
        t[n]=oldprev-a*(1+v)*t[n-1];
        dt[n]=doldprev-a*((1+v)*dt[n-1]+t[n-1]/n);
      }
      auto&AA=(n%2)?Ao:Ae;auto&BB=(n%2)?Bo:Be;int nn=(n%2)?no:ne,indn=n/2;
      for(int j=n%2;j<=n;j+=2){
        int indj=j/2; double phase=((n-j)/2)%2?-1.:1.;
        double value=fac*(b[n]/b[j])*phase*t[j];
        double der=fac*(b[n]/b[j])*phase*(dt[j]+(dfac+dlogb[n]-dlogb[j])*t[j]);
        AA[indn*nn+indj]+=value;BB[indn*nn+indj]+=der;
        if(n!=j){AA[indj*nn+indn]+=value;BB[indj*nn+indn]+=der;}
      }
    }
  }
  for(auto p:{std::pair<std::string,std::vector<double>*>("Ae",&Ae),{"Ao",&Ao},{"Be",&Be},{"Bo",&Bo}}){
    std::ofstream f(prefix+"-"+p.first+".bin",std::ios::binary);f.write((char*)p.second->data(),p.second->size()*sizeof(double));
  }
  std::cout<<"{\"N\":"<<N<<",\"sigma\":"<<s<<",\"M\":"<<M<<",\"q\":"<<q<<",\"frequency_norm_tail_bound\":"<<2*c*std::pow(q,M+1)/(1-q)<<"}\n";
}
