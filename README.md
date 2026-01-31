## 🧬 MOVIE-PULSE-HYBRID-INTELLIGENCE-MATRIX
### Strategic Dual-Engine Recommendation Infrastructure

![Python](https://img.shields.io/badge/python-3.10+-blue.svg)
![Streamlit](https://img.shields.io/badge/Streamlit-1.20+-FF4B4B.svg)
![Status](https://img.shields.io/badge/status-complete-brightgreen.svg)

**MoviePulse** is an enterprise-grade recommendation system that integrates **NLP-driven Content Filtering** with **SVD Matrix Factorization**. By blending metadata analysis (genres, cast, crew) with predictive user-item modeling, the system provides a sophisticated "Hybrid" approach to movie discovery.

---

### System Overview
---
![Dashboard](assets/dashboard_overview.png)
---

### Engine Configuration
---
![Engine](assets/engine_configuration.png)
---

### Strategy Matrix
---
![Matrix](assets/strategy_matrix.png)
---

### Logic Analytics
---
![Logic](assets/logic_analytics.png)
---

## Tech Stack
* **UI/UX**: Streamlit 
* **Analytics**: Plotly Express & Graph Objects
* **Machine Learning**: Scikit-Learn (TF-IDF, Cosine Similarity), Scikit-Surprise (SVD)
* **Data Processing**: Pandas, NumPy, NLTK (PorterStemmer)

## Strategic Engines
The platform utilizes two distinct processing modes:
* **Standard Content-Based (NLP)**: Analyzes movie metadata including genres, cast, crew, and keywords using TF-IDF vectorization and cosine similarity.
* **Hybrid Collaborative (SVD + NLP)**: Re-ranks content candidates using **Singular Value Decomposition** to predict user preferences based on latent factors.



## Repository Structure
* `app.py`: The main Streamlit dashboard application.
* `Movie Recommender System.ipynb`: Content-based filtering development and metadata preprocessing.
* `collaborative_filtering.ipynb`: SVD model training and evaluation using user interaction data.

## Installation & Usage

```bash
# Clone the repository
git clone <repo-url>

# Enter the directory
cd <repo-folder>

# Install dependencies
pip install -r requirements.txt

# Launch the engine
streamlit run app.py