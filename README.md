

# Restaurant Recommendation System

A simple content-based restaurant recommendation system built using **Python and Streamlit**.

## Features
- Suggests restaurants similar to a selected one.
- Interactive web app built with Streamlit.
- Clean, minimal UI.

## How it Works
The model uses cosine similarity to find restaurants similar to a chosen restaurant based on their features (such as cuisine, location, and reviews).

## Project Structure
├── app.py
├── data/
│ ├── zomato_cleaned.csv
│ ├── df.pkl
│ └── similarity.pkl
├── requirements.txt
├── README.md
└── .venv/



## Usage:
- Select or type the name of a restaurant from the dropdown list.
- Click "Show Recommendations" to view a list of similar restaurants.
- Explore different inputs to discover more restaurant suggestions.


## Technologies Used:
- Python 3.10+
- Pandas, NumPy, Scikit-learn
- Streamlit
- Pickle for model persistence


## ⚙ Setup

To get a local copy up and running, follow these simple steps:
```bash
 1. Clone the Repository
      git clone https://github.com/ziakhursheed/Restaurant_Recommendation_System.git
      cd Restaurant_Recommendation_System

 2. Create and Activate a Virtual Environment
                         python -m venv .venv
                         .venv\Scripts\activate      # On Windows
                         # source .venv/bin/activate  # On macOS/Linux

 3. Install Dependencies
                        pip install -r requirements.txt

 4. Run the Application
      streamlit run app.py

## The application will start running locally, and a URL will be displayed in the terminal (usually http://localhost:8501).
Open it in your browser to interact with the recommendation system.


⚠️ Note: The dataset and model files (zomato.csv, similarity.pkl, etc.) are not uploaded due to size limits.
You can download them from KAGGLE and place them in the data/folder.


