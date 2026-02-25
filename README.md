# Movie Recommendation System

This is a Machine Learning project that recommends movies based on genre similarity.

## How it Works
The system uses CountVectorizer to convert genres into numbers and cosine similarity to find similar movies.

## Technologies Used
- Python
- Pandas
- Scikit-Learn
- Streamlit

## How to Run
1. Run model.py
2. Run: python -m streamlit run app.py

## Output

The system shows 5 recommended movies based on selected movie.

NOTE:
The similarity.pkl file is not uploaded due to large size.
To generate it, run the following command:

python model.py
