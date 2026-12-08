import json,sys,numpy as np
src,dst,name=sys.argv[1:4]
ms=json.load(open(src)); d={m["name"]:m for m in ms}
body=np.array(d["body"]["pos"]); head=body[body[:,1]>6.6][::2]
h=np.array(d["hair"]["pos"])
dist=np.array([np.sqrt(((head-p)**2).sum(1)).min() for p in h])
d["hair"]["col"]=np.clip(0.5+dist/0.3*0.5,0.5,1.0).tolist()
d["hair"]["tex"]=f"hn_{name}.png"; d["hair"]["nrm"]=f"hm_{name}.png"
json.dump(ms,open(dst,"w"))
# tips: no heavy shading at the ends so loose strands at the nape don't read as dark spikes
ms=json.load(open(dst)); d={m["name"]:m for m in ms}
h=np.array(d["hair"]["pos"]); ao=np.array(d["hair"]["col"])
lo=h[:,1].min(); ao=np.maximum(ao, np.clip(1-(h[:,1]-lo)/1.2,0,1)*0.9)
d["hair"]["col"]=ao.tolist(); json.dump(ms,open(dst,"w"))
