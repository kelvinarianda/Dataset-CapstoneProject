import streamlit as st
import pandas as pd
import plotly.express as px
from collections import Counter
import ast

# ==========================================
# PAGE CONFIG
# ==========================================

st.set_page_config(

    page_title="Cerovix Data Dashboard",

    page_icon="📊",

    layout="wide"

)

# ==========================================
# CUSTOM CSS
# ==========================================

st.markdown("""

<style>

html, body, [class*="css"] {

    background-color: #050816;
    color: white;
    font-family: 'Segoe UI', sans-serif;

}

.main-title {

    font-size: 52px;
    font-weight: bold;

    background: linear-gradient(
        90deg,
        #FF8A00,
        #FF4D6D
    );

    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;

}

.subtitle {

    color: #B0B3C7;
    font-size: 18px;
    margin-bottom: 30px;

}

.section {

    font-size: 28px;
    font-weight: 600;
    margin-top: 30px;
    margin-bottom: 15px;

}

</style>

""", unsafe_allow_html=True)

# ==========================================
# TITLE
# ==========================================

st.markdown(

'<p class="main-title">Cerovix Data Dashboard</p>',

unsafe_allow_html=True

)

st.markdown(

'<p class="subtitle">Hasil preprocessing dan cleaning dataset AI ATS Matching.</p>',

unsafe_allow_html=True

)

# ==========================================
# LOAD DATA
# ==========================================

cv=pd.read_csv(
    '../Processed/cv_processed.csv'
)

job=pd.read_csv(
    '../Processed/job_processed.csv'
)

pair=pd.read_csv(
    '../Labeled/pair_labeled (1).csv'
)

taxonomy=pd.read_csv(
    '../Skill_Dictionary/skill_taxonomy.csv'
)

# ==========================================
# CV DATASET
# ==========================================

st.markdown(
'<div class="section">CV Processed Dataset</div>',
unsafe_allow_html=True
)

st.dataframe(

    cv[
    [
    'clean_resume',
    'candidate_skills'
    ]
    ].head(10),

    use_container_width=True

)

# ==========================================
# JOB DATASET
# ==========================================

st.markdown(
'<div class="section">Job Description Processed</div>',
unsafe_allow_html=True
)

st.dataframe(

    job[
    [
    'clean_description',
    'required_skills'
    ]
    ].head(10),

    use_container_width=True

)

# ==========================================
# PAIR DATASET
# ==========================================

st.markdown(
'<div class="section">Pair Matching Dataset</div>',
unsafe_allow_html=True
)

st.dataframe(

    pair[
    [
    'candidate_skills',
    'required_skills',
    'matched_skills',
    'missing_skills',
    'match_score'
    ]
    ].head(10),

    use_container_width=True

)

# ==========================================
# SKILL TAXONOMY
# ==========================================

st.markdown(
'<div class="section">Skill Taxonomy</div>',
unsafe_allow_html=True
)

st.dataframe(

    taxonomy.head(10),

    use_container_width=True

)
# ==========================================
# VISUALIZATION
# ==========================================
st.markdown("## 📊 Match Score Distribution")

fig_score = px.histogram(
    pair,
    x='match_score',
    nbins=20,
    title='Distribusi Match Score',
    color_discrete_sequence=['#ff6b00']
)

fig_score.update_layout(
    paper_bgcolor='#0B1120',
    plot_bgcolor='#0B1120',
    font_color='white'
)

st.plotly_chart(
    fig_score,
    use_container_width=True
)

st.info(
    "Sebagian besar kandidat memiliki tingkat kecocokan skill pada kategori menengah hingga tinggi."
)
# ==========================================
# TOP SKILLS
# ==========================================
st.markdown("## 🛠️ Top Skills Kandidat")

all_skills = []

for x in cv['candidate_skills']:

    if isinstance(x, str):

        try:

            skills = ast.literal_eval(x)

            all_skills.extend(skills)

        except:

            pass

skill_count = Counter(all_skills)

top_skills = pd.DataFrame(
    skill_count.most_common(10),
    columns=['Skill', 'Count']
)

fig_skill = px.bar(
    top_skills,
    x='Skill',
    y='Count',
    color='Count',
    title='Top 10 Skill Kandidat'
)

fig_skill.update_layout(
    paper_bgcolor='#0B1120',
    plot_bgcolor='#0B1120',
    font_color='white'
)

st.plotly_chart(
    fig_skill,
    use_container_width=True
)

st.success(
    "Skill communication, leadership, dan excel menjadi skill yang paling sering muncul pada dataset kandidat."
)
# ==========================================
# SKILL CATEGORY DISTRIBUTION
# ==========================================
st.markdown("## 📚 Skill Category Distribution")

fig_tax = px.pie(
    taxonomy,
    names='skill_category',
    title='Distribusi Skill Category'
)

fig_tax.update_layout(
    paper_bgcolor='#0B1120',
    font_color='white'
)

st.plotly_chart(
    fig_tax,
    use_container_width=True
)

st.warning(
    "Kategori skill technical mendominasi dataset dibandingkan soft skill."
)
# ==========================================
# ACCEPTED VS REJECTED
# ==========================================
st.markdown("## ✅ Accepted vs Rejected")

label_count = pair['label'].value_counts()

fig_label = px.pie(
    values=label_count.values,
    names=label_count.index,
    title='Accepted vs Rejected'
)

fig_label.update_layout(
    paper_bgcolor='#0B1120',
    font_color='white'
)

st.plotly_chart(
    fig_label,
    use_container_width=True
)

st.info(
    "Sebagian besar kandidat berhasil memenuhi lebih dari 50% requirement pekerjaan."
)

# ==========================================
# DATA SUMMARY
# ==========================================

st.markdown(
'<div class="section">Dataset Summary</div>',
unsafe_allow_html=True
)

col1,col2,col3,col4=st.columns(4)

col1.metric(
"Total CV",
len(cv)
)

col2.metric(
"Total Job",
len(job)
)

col3.metric(
"Total Pair",
len(pair)
)

col4.metric(
"Total Skills",
len(taxonomy)
)