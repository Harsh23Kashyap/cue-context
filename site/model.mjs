export function evaluate(v){
 const {p,s,t,q,u,a,F,M,C}=v;
 if(Object.values(v).some(x=>!Number.isFinite(x))||[p,s,t,q,u,a].some(x=>x<0||x>1)||[F,M,C].some(x=>x<0))throw Error('Use probabilities from 0 to 1 and nonnegative costs.');
 const policies=Object.fromEntries(['cue','immediate','always','adaptive'].map(k=>[k,{fp:0,fn:0,questions:0,loss:0}])); const branches=[];
 for(let r=0;r<2;r++){
  const hit=q*s+(1-q)*u,alarm=q*(1-t)+(1-q)*u;
  const yes=p*(r?hit:1-hit),no=(1-p)*(r?alarm:1-alarm),mass=yes+no;
  const immediate=no*F<=yes*M+1e-12;let fp=0,fn=0;
  for(let z=0;z<2;z++){const y=yes*(z?a:1-a),n=no*(z?1-a:a);if(n*F<=y*M+1e-12)fp+=n;else fn+=y;}
  const immediateLoss=Math.min(no*F,yes*M),questionLoss=fp*F+fn*M+mass*C,ask=questionLoss<immediateLoss-1e-12;
  branches.push({reaction:r,mass,posterior:mass?yes/mass:null,ask,immediate,immediateLoss,questionLoss});
  for(const [name,out] of Object.entries(policies)){
   const requested=name==='always'||name==='adaptive'&&ask;
   if(requested){out.fp+=fp;out.fn+=fn;out.questions+=mass;}
   else if(name==='cue'?r:immediate)out.fp+=no;else out.fn+=yes;
  }
 }
 for(const o of Object.values(policies))o.loss=o.fp*F+o.fn*M+o.questions*C;
 return {policies,branches};
}
