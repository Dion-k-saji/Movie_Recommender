import streamlit as st
import pickle
import pandas as pd
from sklearn.metrics.pairwise import cosine_similarity
import base64

# ---- SET BACKGROUND + BLACK LAYER ----
def add_bg(image_path):
    with open(image_path, "rb") as f:
        data = f.read()
    encoded = base64.b64encode(data).decode()

    st.markdown(
        f"""
        <style>
        /* Background Image */
        .stApp {{
            background: url("data:image/jpg;base64,{encoded}");
            background-size: cover;
            background-position: center;
            background-attachment: fixed;
            position: relative;
        }}

        /* Thick Black Layer (Coating) */
        .stApp::before {{
            content: "";
            position: absolute;
            top: 0;
            left: 0;
            width: 100%;
            height: 100%;
            background: rgba(0,0,0,0.85);   /* <-- Black Layer Here */
            z-index: 0;                      /* behind UI */
        }}

        /* Make UI elements appear above overlay */
        .stApp > * {{
            position: relative;
            z-index: 1;
        }}

        h1, h2, h3, label, p, div {{
        color: white !important;
    }}

    
    div[data-baseweb="select"] > div {{
        height: 55px;              
        padding: 5px;             
        font-size: 20px;           
        border-radius: 8px;        
    }}

    div[data-baseweb="select"] {{
        width: 450px !important;   
    }}

    /* Netflix Button */
    .stButton>button {{
        background-color: #E50914;
        color: white;
        border-radius: 5px;
        border: none;
        font-size: 18px;
        padding: 10px 20px;
    }}

    .stButton>button:hover {{
        background-color: #B20710;
    }}
    </style>
    """,
    unsafe_allow_html=True
)

# Add background
add_bg("108069438-5ee79d80-7089-11eb-8264-08fdda7e0d11.jpg")


# ---- MOVIE RECOMMENDER ----
if 'movie.dict' not in st.session_state:
    with open('movie_dict.pkl','rb') as obj1:
        movie=pickle.load(obj1)
    st.session_state['movie.dict']=movie

def recommend_movies(movie_name,n=5):
    movie_dict=st.session_state['movie.dict']
    if movie_name in movie_dict:
        movie_vector=movie_dict[movie_name]
        cosine_values={}
        for movie,vector in movie_dict.items():
            if movie!=movie_name:
                cosine_values[movie]=cosine_similarity([vector],[movie_vector])[0][0]
        return list(dict(sorted(cosine_values.items(),key=lambda x:x[1],reverse=True)[:n]).keys())
    else:
        return None

st.title("🎬 Movie Recommender App")

movie = st.selectbox('Select a movie', list(st.session_state['movie.dict'].keys()))
button = st.button('Recommend')
df=pd.read_csv("imdb_top_1000.csv")
col1,col2=st.columns([1,1])

def get_high_quality_image(url, width=600, height=900):
    if "UX" in url:
        url = url.replace("UX67", f"UX{width}")
    if "UY" in url:
        url = url.replace("UY98", f"UY{900}")  
    
    if "CR" in url:
        url = url.replace("CR0,0,67,98", f"CR0,0,{width},{height}")
        url = url.replace("CR2,0,67,98", f"CR2,0,{900},{1200}")
    
    return url


if button:
    res=recommend_movies(movie,n=6)
    with col1:
        for i in res[:3]:
            st.subheader(f"Series Title: {i}")
            director=df.loc[df['Series_Title']==i,"Director"].iloc[0]
            st.write(f"Director : {director}")
            link=df.loc[df['Series_Title']==i,"Poster_Link"].iloc[0]
            st.image(get_high_quality_image(link))
            st.write("_"*1000)
    
    with col2:
        for i in res[3:]:
            st.subheader(f"Series Title: {i}")
            director=df.loc[df['Series_Title']==i,"Director"].iloc[0]
            st.write(f"Director : {director}")
            link=df.loc[df['Series_Title']==i,"Poster_Link"].iloc[0]
            st.image(get_high_quality_image(link),200,200)
            st.write("_"*1000)
