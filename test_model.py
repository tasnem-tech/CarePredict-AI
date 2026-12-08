from model import generate, train, FEATURES
import numpy as np
import joblib

def test_generator():
    x,y=generate(100); a,b=generate(100)
    assert list(x.columns)==FEATURES
    assert x.equals(a) and np.array_equal(y,b)
    assert set(y)=={0,1}

def test_training(tmp_path):
    metrics=train(tmp_path)
    assert 0<=metrics['roc_auc']<=1
    m=joblib.load(tmp_path/'model.joblib')
    x,_=generate(10)
    assert np.allclose(m.predict_proba(x).sum(axis=1),1)
