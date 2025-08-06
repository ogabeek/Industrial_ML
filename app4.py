
feature_options = {
    'source_information_enc': ['Google Search','Alumni','Missing','A Friend / Word-of-mouth','Instagram','Family','Other','LinkedIn','MS','Web','Unbounce','Early Bird','Linkedin','WEB','Studyportals','Facebook','Google','In the press / media','instagram','A friend or someone I know','Codeforces','facebook','codeforces','Masterstudies','My school / University'],
    'source_company_enc': ['Missing','PhazeRo','Harbour.Space','AltaIR Capital','Axialent','Giga by UNICEF-ITU','INNOVERA.AI','WEVY','Noventiq','BIMBA y LOLA','Miinta','Bending Spoons','Dynamico AI','PDO','Quadrivia','OneRagtime','B.Grimm','Mediquo','Vodafone','GIGA By Unicef'],
    'utm_source_enc': ['google','Missing','masterstudies','direct','linkedin','studyportals','Other','Facebook','facebook','Azerbaidjan-2024','Forms','Google','codeforces','codeforces-talentpool','taplink','BCN_B2B_pdo_apprenticeships','Import'],
    'deal_type_enc': ['Missing','B2C','B2B'],
    'finance_source_plan_enc': ['Self-funded','I need financial assistance with tuition fee and living allowance','Other','I need financial assistance with tuition fee','Business or Government funding','Self funding','I need a scholarship','Government-funded','Student loan','Company-funded'],
    'degree_enc': ['Bachelor','Missing','Master','Foundation','Short Course'],
    'gender_enc': ['Male','Missing','Female','Other'],
    'work_need_enc': ['Yes','Missing','No','I have my own startup'],
    'import_quarter_enc': ['2025Q2','2025Q1','2025Q3','2016Q1','2016Q2','2016Q3','2016Q4','2017Q1','2017Q2','2017Q3','2017Q4','2018Q1','2018Q2','2018Q3','2018Q4','2019Q1','2019Q2','2019Q3','2019Q4','2020Q1','2020Q2','2020Q3','2020Q4','2021Q1','2021Q2','2021Q3','2021Q4','2022Q1','2022Q2','2022Q3','2022Q4','2023Q1','2023Q2','2023Q3','2023Q4','2024Q1','2024Q2','2024Q3','2024Q4','2015Q4'],
    'country_enc': ['Bangladesh','Myanmar','Spain','Missing','Indonesia','Thailand','Egypt','India','Other','Nigeria','Pakistan','United States','USA','Algeria','Tunisia','Turkey','Brazil','Ghana','Germany','Morocco','Italy','South Africa','Mexico','Azerbaijan','Colombia','Russian Federation','Oman','Philippines'],
    'campus_enc': ['Bangkok','Barcelona','Missing'],
    'deal_owner_enc': ['Maria Kanbina ','Makhacha Jitreekan','Other','Anastasia Sivolobchik','Sanzhar Esenaliev','Natalia Zhuravleva','Polina Nazarova','Saba Tolordava','Veronika Soboleva','Cristian Rotari','Norge Vizcay','Ian Johnson','Torntanat Cheng','Ivonne Schippers','Cristian Duque','Nazareno Clemente','Ali Esmaeili','Mehdi Fakhkhari','Stephania Weitzner','Viktoria Vinokurova','Ekaterina Nosova','Dingo Keidar','AC - Digital Team','Chaymaa Rhassate','Thess Lindblom','Laman Ibrahimova','Maria Kanbina Petukhova','Delfina Van Thienen','Natalia Chopra','Lubov Grigorieva','Chingiz Ibragimov','Tamino Jakobs','Laura Ferro','Angel Hardeveld','Pitchpatu Waiyachote','Maria Petukhova','Jump Cheng'],
    'programme_enc': ['Data Science','High-Tech Entrepreneurship','Missing','Digital Marketing','Front-End Development','Interaction Design','Computer Science','Math As A Second Language','Cyber Security','Fintech','Super Cities','Product Management','Digital Transformation','Course Based','Robotics'],
}
impact_info = {
    'source_information_enc': {
        'Masterstudies': 0.90, 'Alumni': 0.80, 'Studyportals': 0.78,
        'A Friend / Word-of-mouth': 0.77, 'Family': 0.77, 'In the press / media': 0.73,
        'LinkedIn': 0.73, 'Google Search': 0.71, 'Facebook': 0.71,
        'My school / University': 0.67, 'facebook': 0.40, 'Codeforces': 0.39,
        'instagram': 0.34, 'codeforces': 0.26, 'Web': 0.05, 'Early Bird': 0.04,
        'Unbounce': 0.02, 'Linkedin': 0.01, 'MS': 0.00
    },
    'campus_enc': {
        'Barcelona': 0.30, 'Bangkok': 0.21, 'Missing': 0.01
    },
    'source_company_enc': {
        'Dynamico AI': 1.00, 'Quadrivia': 0.70, 'Mediquo': 0.67,
        'Harbour.Space': 0.57, 'Miinta': 0.57, 'AltaIR Capital': 0.49,
        'Bending Spoons': 0.38, 'OneRagtime': 0.33, 'WEVY': 0.33,
        'BIMBA y LOLA': 0.31, 'INNOVERA.AI': 0.28, 'Giga by UNICEF-ITU': 0.27,
        'PhazeRo': 0.26, 'B.Grimm': 0.25, 'Axialent': 0.25,
        'Noventiq': 0.19, 'PDO': 0.11, 'Vodafone': 0.00, 'GIGA By Unicef': 0.00
    },
    'utm_source_enc': {
        'direct': 0.43, 'studyportals': 0.39, 'google': 0.27,
        'Other': 0.22, 'linkedin': 0.15, 'taplink': 0.15,
        'facebook': 0.12, 'codeforces-talentpool': 0.11,
        'codeforces': 0.06, 'masterstudies': 0.05,
        'Import': 0.01, 'Forms': 0.01,
        'BCN_B2B_pdo_apprenticeships': 0.01, 'Azerbaidjan-2024': 0.01,
        'Facebook': 0.00, 'Google': 0.00
    },
    'deal_type_enc': {
        'B2C': 0.28, 'B2B': 0.23
    },
    'degree_enc': {
        'Short Course': 0.66, 'Foundation': 0.44,
        'Bachelor': 0.17, 'Master': 0.14
    },
    'programme_enc': {
        'Course Based': 1.00, 'Digital Transformation': 0.52,
        'Math As A Second Language': 0.45, 'Product Management': 0.19,
        'Computer Science': 0.18, 'Front-End Development': 0.17,
        'Data Science': 0.17, 'Digital Marketing': 0.16,
        'High-Tech Entrepreneurship': 0.16, 'Cyber Security': 0.13,
        'Interaction Design': 0.12, 'Fintech': 0.12,
        'Super Cities': 0.00, 'Robotics': 0.00
    },
    'country_enc': {
        'Myanmar': 0.44, 'Thailand': 0.28, 'Pakistan': 0.24,
        'United States': 0.22, 'Spain': 0.22, 'Russian Federation': 0.22,
        'Oman': 0.21, 'Bangladesh': 0.21, 'Turkey': 0.14,
        'Ghana': 0.14, 'Morocco': 0.09, 'Colombia': 0.09,
        'Brazil': 0.08, 'Mexico': 0.07, 'Algeria': 0.07,
        'Tunisia': 0.07, 'Indonesia': 0.06, 'Azerbaijan': 0.03,
        'USA': 0.02
    },
    'gender_enc': {
        'Other': 0.45, 'Male': 0.19, 'Female': 0.18, 'Missing': 0.05
    },
    'deal_owner_enc': {
        'Laman Ibrahimova': 0.41, 'Natalia Zhuravleva': 0.39,
        'Maria Kanbina Petukhova': 0.38, 'Polina Nazarova': 0.37,
        'Saba Tolordava': 0.34, 'Maria Kanbina ': 0.27,
        'Lubov Grigorieva': 0.27, 'Makhacha Jitreekan': 0.24,
        'Chaymaa Rhassate': 0.23, 'Sanzhar Esenaliev': 0.21,
        'Anastasia Sivolobchik': 0.00, 'Cristian Rotari': 0.00,
        'Cristian Duque': 0.00, 'Delfina Van Thienen': 0.00,
        'Dingo Keidar': 0.00, 'Ekaterina Nosova': 0.00,
        'Ian Johnson': 0.00, 'Ivonne Schippers': 0.00,
        'Jump Cheng': 0.00, 'Laura Ferro': 0.00,
        'Mehdi Fakhkhari': 0.00, 'Natalia Chopra': 0.00,
        'Norge Vizcay': 0.00, 'Pitchpatu Waiyachote': 0.00,
        'Polina Nazarova': 0.37, 'Quinovia': 0.00,
        'Sanzhar Esenaliev': 0.21, 'Stephania Weitzner': 0.00,
        'Torntanat Cheng': 0.00, 'Veronika Soboleva': 0.00,
        'Thess Lindblom': 0.00, 'Chingiz Ibragimov': 0.00,
        'Angel Hardeveld': 0.00, 'Laman Ibrahimova': 0.41,
        'Chaymaa Rhassate': 0.23
    },
    'finance_source_plan_enc': {
        'Company-funded': 0.86, 'Government-funded': 0.80,
        'I need financial assistance with tuition fee': 0.76,
        'Student loan': 0.74, 'Self-funded': 0.73,
        'I need financial assistance with tuition fee and living allowance': 0.73,
        'Other': 0.10, 'I need a scholarship': 0.03,
        'Self funding': 0.01, 'Business or Government funding': 0.01
    },
    'import_quarter_enc': {
        '2023Q3': 0.28, '2024Q3': 0.27, '2025Q3': 0.23,
        '2024Q4': 0.20, '2023Q1': 0.19, '2024Q2': 0.18,
        '2023Q4': 0.17, '2022Q4': 0.17, '2023Q2': 0.16,
        '2025Q1': 0.09, '2019Q4': 0.01, '2020Q2': 0.01,
        '2020Q3': 0.01, '2018Q3': 0.01, '2017Q3': 0.01,
        '2020Q1': 0.01, '2018Q2': 0.01, '2019Q1': 0.01,
        '2018Q1': 0.01, '2015Q4': 0.00
    },
    'work_need_enc': {}
}
import streamlit as st
import pickle
import pandas as pd
import xgboost as xgb
import altair as alt

# Custom CSS for fun styling
st.markdown(
    '''
    <style>
    .main {{ background-color: #f0f8ff; }}
    .stMetric {{ border-radius: 15px; padding: 10px; box-shadow: 2px 2px 5px #aaa; }}
    </style>
    ''', unsafe_allow_html=True
)

# Page configuration
st.set_page_config(
    page_title="🎓 Application Acceptance Predictor 🎉",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Sidebar branding
with st.sidebar:
    st.image("https://raw.githubusercontent.com/streamlit/streamlit/develop/frontend/public/icons/favicon.ico", width=100)
    st.title("Uni AI Coach")
    st.write("Predict your admission success!")

# Load model
@st.cache_resource
def load_model(path):
    with open(path, 'rb') as f:
        return pickle.load(f)

model = load_model('model.pkl')
booster = model.get_booster()

# Thresholds & bounds
display_threshold = 0.5
NUMERIC_BOUNDS = {'age': (14,100), 'achievements_score': (0,10), 'documents_score': (0,6), 'referral': (0,1)}


st.title("🎓 Will my application be accepted? 🎓")
st.write("Fill in your details and click Predict. Let’s see your chances! 🚀")

with st.form("prediction_form"):
    st.header("🔍 Applicant Profile")
    # Categorical
    with st.expander("📋 Categorical Features", expanded=True):
        col1, col2 = st.columns(2)
        user_input = {}
        for i, (feat, opts) in enumerate(feature_options.items()):
            target = col1 if i % 2 == 0 else col2
            user_input[feat] = target.selectbox(
                feat.replace('_',' ').title(),
                opts,
                format_func=lambda x, f=feat: (
                    f"✅ {x} ({impact_info[f][x]*100:.2f}% positive)"
                    if impact_info.get(f,{}).get(x,0)>=display_threshold
                    else f"❌ {x} ({impact_info.get(f,{}).get(x,0)*100:.2f}% positive)"
                ) if x in impact_info.get(feat,{}) else x
            )
    # Numeric with gauges
    with st.expander("📊 Numeric Features & Gauges", expanded=True):
        cols = st.columns(4)
        metrics = ['age','achievements_score','documents_score','referral']
        user_vals = {}
        for i, key in enumerate(metrics):
            low, high = NUMERIC_BOUNDS[key]
            if key=='referral':
                val = cols[i].selectbox('Referral', [0,1])
            elif key=='age':
                val = cols[i].number_input('Age', low, high, int((low+high)/2))
            else:
                val = cols[i].slider(key.replace('_',' ').title(), low, high, int((low+high)/2))
            pct = (val - low) / (high - low)
            df_g = pd.DataFrame({'pct': [pct]})
            gauge = alt.Chart(df_g).mark_arc(innerRadius=50, outerRadius=70).encode(
                theta=alt.Theta('pct:Q', stack=False, scale=alt.Scale(domain=[0,1])),  # gauge fraction
                color=alt.Color('pct:Q', scale=alt.Scale(domain=[0,1], scheme='greens'))
            )
            cols[i].altair_chart(gauge, use_container_width=True)
            cols[i].caption(f"{val} → {pct*100:.2f}th pct")
            user_vals[key] = val
        user_input.update(user_vals)
    submitted = st.form_submit_button("🎯 Predict")

if submitted:
    df = pd.DataFrame([user_input])
    for c in feature_options:
        df[c] = df[c].astype('category')
    df = df[booster.feature_names]
    proba = float(booster.predict(xgb.DMatrix(df, enable_categorical=True))[0])

    st.subheader("🚦 Prediction Result")
    # Show progress as percentage
    st.progress(int(proba * 100))
    st.metric(label="Chance of Acceptance", value=f"{proba:.2%}")
    if proba >= display_threshold:
        st.balloons()
    else:
        st.snow()

    # Sidebar threshold adjust
    threshold = st.sidebar.slider('Threshold', 0.0, 1.0, display_threshold)
    prediction = int(proba >= threshold)
    st.sidebar.metric("Prediction", prediction)
