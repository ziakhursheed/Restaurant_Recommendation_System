

import streamlit as st
import pickle
import pandas as pd

# Load data and similarity matrix
df = pickle.load(open('data/df.pkl', 'rb'))
similarity = pickle.load(open('data/similarity.pkl', 'rb'))

# App title
st.set_page_config(page_title="Restaurant Recommender", page_icon="🍴", layout="centered")

st.title("🍽️ Restaurant Recommendation System")
st.markdown(
    "<p style='font-size:18px;'>Discover restaurants similar to your favorites!</p>",
    unsafe_allow_html=True
)

# Dropdown to select restaurant
restaurant_list = df['name'].values
selected_restaurant = st.selectbox("Type or select a restaurant:", restaurant_list)

# Recommendation function
def recommend(restaurant_name, n=10):
    if restaurant_name not in df['name'].values:
        return []
    
    index = df[df['name'] == restaurant_name].index[0]
    distances = similarity[index]
    restaurant_list = sorted(
        list(enumerate(distances)), reverse=True, key=lambda x: x[1]
    )[1:n+1]
    
    return [df.iloc[i[0]]['name'] for i in restaurant_list]

# Display recommendations
if st.button("✨ Show Recommendations"):
    recommendations = recommend(selected_restaurant)
    st.subheader(f"Top Restaurants similar to **{selected_restaurant}**:")
    st.markdown("---")
    
    for idx, name in enumerate(recommendations, 1):
        st.write(f"🍴 **{idx}. {name}**")

st.markdown("---")
st.caption("Built with ❤️ using Streamlit")
