import streamlit as st
import pandas as pd
import joblib
from pathlib import Path
from model import FEATURES
st.title('CarePredict AI')
st.warning('Synthetic-data demonstration only. Not for clinical decisions.')
path=Path('artifacts/model.joblib')
if not path.exists():
    st.error('Run python model.py first.');st.stop()
@st.cache_resource
def load_model(): return joblib.load(path)
m=load_model()
values=[st.slider('Age',40,95,70),st.slider('Prior admissions',0,10,1),st.slider('Medication count',0,20,5),st.slider('Mobility score (higher is better)',0,10,5),st.slider('Chronic conditions',0,5,2)]
if st.button('Calculate simulated risk'):
    st.metric('Simulated model probability',f'{m.predict_proba(pd.DataFrame([values],columns=FEATURES))[0,1]:.1%}')
    st.caption('Global feature importance, not an individual explanation.')
    st.bar_chart(pd.Series(m.feature_importances_,index=FEATURES))
