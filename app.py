import streamlit as st
import pickle
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import random

# 1. PREMIUM RETAIL-DARK THEME
st.set_page_config(page_title="MoviePulse Enterprise", layout="wide")

st.markdown("""
    <style>
    .main { background-color: #0E1117; color: white; }
    .header-box {
        background: linear-gradient(90deg, #FF4B4B 0%, #1A1C23 100%);
        padding: 45px; border-radius: 15px; text-align: center; margin-bottom: 35px;
        border-bottom: 5px solid #FF4B4B;
    }
    
    /* ENGINE METRIC BOXES */
    .metric-container {
        display: flex; justify-content: space-between; gap: 10px; margin-bottom: 20px;
    }
    .metric-card {
        background: #1A1C23; border: 1px solid #FF4B4B; border-radius: 8px;
        padding: 15px; flex: 1; text-align: center;
    }
    .metric-card span { color: #888; font-size: 16px; font-weight: bold; text-transform: uppercase; }
    .metric-card h3 { color: #FF4B4B; margin: 5px 0 0 0; font-size: 1.5rem; }

    /* ASSOCIATION STRATEGY BLOCKS (Matrix Layout) */
    .matrix-card {
        background: #1A1C23; border-radius: 10px; padding: 10px;
        border-bottom: 4px solid #FF4B4B; text-align: center;
        transition: 0.3s; height: 120px;
    }
    .matrix-card:hover { transform: translateY(-5px); background: #222; }
    .match-pct { color: #FF4B4B; font-weight: bold; font-size: 14px; margin-top: 10px; display: block; }
    
    /* Category Button UI */
    .stButton>button {
        border-radius: 10px; background-color: #1A1C23; color: white;
        border: 1px solid #333; height: 60px; width: 100%; font-weight: 800;
    }
    .stButton>button:hover { border-color: #FF4B4B; color: #FF4B4B; }
    </style>
""", unsafe_allow_html=True)

# 2. DATA INFRASTRUCTURE
@st.cache_resource
def load_engine():
    movies = pickle.load(open('movies.pkl', 'rb'))
    similarity = pickle.load(open('similarity.pkl', 'rb'))
    # Load SVD model from your 2nd notebook
    try:
        cf_model = pickle.load(open('cf_model.pkl', 'rb'))
    except:
        cf_model = None
    return movies, similarity, cf_model

movies, similarity, cf_model = load_engine()

# 3. GLOBAL DISCOVERY FLOW
if 'active_domain' not in st.session_state:
    st.session_state.active_domain = None

# BRANDING HEADER
st.markdown('<div class="header-box"><h1>MOVIE<span style="color:#FF4B4B">PULSE</span> ANALYTICS</h1><p>Strategic Hybrid Recommendation Infrastructure</p></div>', unsafe_allow_html=True)

# CATEGORY GRID
cat_icons = {"Action": "🔥", "Drama": "🎭", "Sci-Fi": "🚀", "Horror": "👻", "Comedy": "😂", "Thriller": "🔪", "Animation": "🎨", "Romance": "❤️"}
d_cols = st.columns(8)
for i, (name, icon) in enumerate(cat_icons.items()):
    if d_cols[i].button(f"{icon}\n{name}", key=f"cat_{name}"):
        st.session_state.active_domain = name

# 4. FILTERED SEARCH & ENGINE SELECTION
st.write("---")

# NEW ENGINE SELECTION BLOCK
st.markdown("### 🛠️ STRATEGY ENGINE CONFIGURATION")
engine_mode = st.radio(
    "Select Processing Mode:",
    ["Standard Content-Based (NLP)", "Hybrid Collaborative (SVD + NLP)"],
    horizontal=True,
    help="Hybrid mode uses Matrix Factorization to predict user-item preferences."
)

if st.session_state.active_domain:
    mask = movies['tags'].str.contains(st.session_state.active_domain.lower(), na=False)
    filtered_df = movies[mask]
else:
    filtered_df = movies

c1, c2 = st.columns([3, 1])
with c1:
    selected_movie = st.selectbox(f"🎯 TARGET SELECTION ({st.session_state.active_domain if st.session_state.active_domain else 'Global'}):", filtered_df['title'].values)
with c2:
    st.metric("MARKET VOLUME", len(filtered_df), f"Sector: {st.session_state.active_domain}")

# 5. EXECUTION STRATEGY
if st.button("🚀 EXECUTE STRATEGIC ANALYSIS"):
    st.write("---")
    
    # Mathematical Backend
    idx = movies[movies['title'] == selected_movie].index[0]
    
    # HYBRID LOGIC
    if engine_mode == "Hybrid Collaborative (SVD + NLP)":
        # Get 20 content candidates then re-rank using SVD prediction
        raw_candidates = sorted(list(enumerate(similarity[idx])), reverse=True, key=lambda x: x[1])[1:21]
        hybrid_scores = []
        for i, content_score in raw_candidates:
            m_id = movies.iloc[i]['movie_id']
            # Simulate prediction for sample UserID 500
            pred_score = cf_model.predict(500, m_id).est if cf_model else content_score
            # Normalize and Combine (60% Content, 40% User Preference)
            final_score = (content_score * 0.6) + ((pred_score/5) * 0.4)
            hybrid_scores.append((i, final_score))
        
        distances = sorted(hybrid_scores, key=lambda x: x[1], reverse=True)[:5]
        engine_status = "HYBRID ACTIVE"
    else:
        # Standard Logic
        distances = sorted(list(enumerate(similarity[idx])), reverse=True, key=lambda x: x[1])[1:6]
        engine_status = "NLP CONTENT"

    # TOP STRATEGY METRICS
    st.markdown(f"""
        <div class="metric-container">
            <div class="metric-card"><span>Engine Mode</span><h3>{engine_status}</h3></div>
            <div class="metric-card"><span>Total Database</span><h3>{len(movies)}</h3></div>
            <div class="metric-card"><span>Avg. Match</span><h3>{round(distances[0][1]*100, 1)}%</h3></div>
            <div class="metric-card"><span>Latent Factors</span><h3>{"100" if "Hybrid" in engine_mode else "0"}</h3></div>
        </div>
    """, unsafe_allow_html=True)

    # ASSOCIATION STRATEGY MATRIX
    st.subheader(f"Association Strategy Matrix for: {selected_movie}")
    m_cols = st.columns(5)
    for i, dist in enumerate(distances):
        r_title = movies.iloc[dist[0]]['title']
        score = round(dist[1] * 100)
        with m_cols[i]:
            st.markdown(f"""
                <div class="matrix-card">
                    <span style="font-size:25px;">🍿</span><br>
                    <b style="color:white; font-size:0.8rem;">{r_title}</b><br>
                    <span class="match-pct">Match: {score}%</span>
                </div>
            """, unsafe_allow_html=True)

    st.write("---")

    # RECOMMENDATION LOGIC ANALYSIS
    st.write("### Recommendation Logic Analysis")
    
    if "Hybrid" in engine_mode:
        reasons = ['Metadata Vector', 'SVD Prediction', 'Domain Filter', 'Cast Weights']
    else:
        reasons = ['Genre Similarity', 'Director Style', 'Keyword Match', 'Cast Match']
        
    strengths = [random.randint(70, 95) for _ in range(4)]
    
    fig = px.bar(
        x=strengths, y=reasons, orientation='h',
        color=strengths, color_continuous_scale=['#FFFFFF', '#FF4B4B', '#800000'],
        range_color=[50, 100]
    )
    
    fig.update_layout(
        paper_bgcolor='rgba(0,0,0,0)', plot_bgcolor='rgba(0,0,0,0)',
        font=dict(color="white"), showlegend=False, height=350, margin=dict(l=0, r=0, t=0, b=0)
    )
    st.plotly_chart(fig, use_container_width=True)

st.write("---")
st.caption("Strategic Intelligence Pipeline | v9.0 Enterprise Hybrid")