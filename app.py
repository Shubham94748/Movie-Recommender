import streamlit as st
import pickle
import pandas as pd
import time
st.set_page_config(page_title="Movi Recommender", layout="wide")

st.markdown("""
<style>
/* Page background */
.stApp {
  background: #f6f7fb;
}

/* Centered container look */
.main .block-container {
  max-width: 980px;
  padding-top: 2.2rem;
  padding-bottom: 2.5rem;
}

/* Header */
.hero {
  background: white;
  border: 1px solid rgba(15, 23, 42, 0.08);
  border-radius: 18px;
  padding: 22px 22px;
  box-shadow: 0 12px 28px rgba(15,23,42,0.06);
  margin-bottom: 18px;
}
.hero h1 {
  margin: 0;
  font-size: 34px;
  font-weight: 800;
  letter-spacing: -0.3px;
  color: #0f172a;
}
.hero p {
  margin: 6px 0 0 0;
  font-size: 15.5px;
  color: rgba(15, 23, 42, 0.65);
}

/* Card sections */
.card {
  background: white;
  border: 1px solid rgba(15, 23, 42, 0.08);
  border-radius: 18px;
  padding: 18px 18px;
  box-shadow: 0 10px 22px rgba(15,23,42,0.05);
  margin-top: 14px;
}

/* Label style */
.small-label {
  font-size: 13px;
  color: rgba(15, 23, 42, 0.60);
  margin-bottom: 6px;
}

/* Primary button */
.stButton > button {
  width: 100%;
  border-radius: 12px !important;
  padding: 0.8rem 1rem !important;
  border: 1px solid rgba(15,23,42,0.12) !important;
  background: #0f172a !important;
  color: white !important;
  font-weight: 700 !important;
}
.stButton > button:hover {
  background: #111c33 !important;
}

/* Inputs */
div[data-baseweb="select"] > div {
  border-radius: 12px !important;
}

/* Result item */
.result {
  border: 1px solid rgba(15,23,42,0.08);
  background: #fbfbfe;
  border-radius: 14px;
  padding: 12px 14px;
  margin: 10px 0;
  display: flex;
  align-items: center;
  gap: 10px;
}
.badge {
  width: 30px;
  height: 30px;
  border-radius: 10px;
  background: rgba(15, 23, 42, 0.08);
  display: grid;
  place-items: center;
  font-weight: 800;
  color: #0f172a;
}
.result-title {
  font-weight: 700;
  color: #0f172a;
  font-size: 16px;
}
.result-sub {
  color: rgba(15, 23, 42, 0.60);
  font-size: 13px;
  margin-top: 2px;
}

/* Footer note */
.footer-note {
  text-align: center;
  margin-top: 18px;
  color: rgba(15,23,42,0.55);
  font-size: 12.5px;
}
</style>
""", unsafe_allow_html=True)

def recommend(movie):
    movie_index = movies[movies['title'] == movie].index[0]
    distances = similarity[movie_index]

    movies_list = sorted(list(enumerate(distances)), reverse=True, key=lambda x: x[1])[1:6]

    recommended_movies = []
    for i in movies_list:
        movie_id = i[0] 
        recommended_movies.append(movies.iloc[i[0]].title)
    return recommended_movies

movies_dict = pickle.load(open('new_movie_list.pkl', 'rb'))
movies = pd.DataFrame(movies_dict)

similarity = pickle.load(open('new_similarity.pkl', 'rb'))

st.markdown("""
<div class="hero">
  <h1>Shuhbam Jangra Movi Recomender</h1>
  <p>Select your favouret movie to get recommending</p>
</div>
""", unsafe_allow_html=True)

left, right = st.columns([1.35, 1], gap="large")

with left:
    st.markdown('<div class="card">', unsafe_allow_html=True)
    st.markdown('<div class="small-label">Select a movie</div>', unsafe_allow_html=True)

    select = st.selectbox(
        " ",  
        movies['title'].values
    )

    st.caption("Tip: Start typing to quickly search in the dropdown.")
    st.markdown('</div>', unsafe_allow_html=True)

with right:
    st.markdown('<div class="card">', unsafe_allow_html=True)
    st.markdown('<div class="small-label">Action</div>', unsafe_allow_html=True)

    run = st.button("Recommend")
    st.caption("You’ll see results below in a clean list.")
    st.markdown('</div>', unsafe_allow_html=True)

if run:
    with st.spinner("Generating recommendations..."):
        time.sleep(0.8)
        recommendations = recommend(select)

    st.markdown('<div class="card">', unsafe_allow_html=True)
    st.subheader("Recommended for you")

    for idx, movie in enumerate(recommendations, start=1):
        st.markdown(f"""
        <div class="result">
          <div class="badge">{idx}</div>
          <div>
            <div class="result-title">{movie}</div>
            <div class="result-sub">Based on similarity with: <b>{select}</b></div>
          </div>
        </div>
        """, unsafe_allow_html=True)

    st.markdown('</div>', unsafe_allow_html=True)

st.markdown('<div class="footer-note">Built with Streamlit • Classic UI</div>', unsafe_allow_html=True)
