import numpy as np
import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import roc_auc_score, average_precision_score, classification_report
import joblib
import json
from pathlib import Path
FEATURES = ['age','prior_admissions','medication_count','mobility_score','chronic_conditions']
def generate(n=3000, seed=42):
    r=np.random.default_rng(seed)
    X=pd.DataFrame(dict(age=r.integers(40,96,n),prior_admissions=r.poisson(1.2,n),medication_count=r.poisson(5,n),mobility_score=r.integers(0,11,n),chronic_conditions=r.integers(0,6,n)))
    z=-3.8+.025*(X.age-60)+.55*X.prior_admissions+.09*X.medication_count-.18*X.mobility_score+.45*X.chronic_conditions
    y=r.binomial(1,1/(1+np.exp(-z)))
    return X,y

def train(output='artifacts'):
    X,y=generate()
    a,b,c,d=train_test_split(X,y,test_size=.25,random_state=42,stratify=y)
    m=RandomForestClassifier(n_estimators=150,min_samples_leaf=12,random_state=42,n_jobs=-1)
    m.fit(a,c)
    p=m.predict_proba(b)[:,1]
    metrics={'roc_auc':roc_auc_score(d,p),'average_precision':average_precision_score(d,p),'test_prevalence':float(d.mean()),'test_size':len(d),'classification_report':classification_report(d,p>=.5,output_dict=True,zero_division=0)}
    path=Path(output);path.mkdir(exist_ok=True,parents=True)
    joblib.dump(m,path/'model.joblib');(path/'metrics.json').write_text(json.dumps(metrics,indent=2))
    print(json.dumps(metrics,indent=2));return metrics
if __name__=='__main__': train()
