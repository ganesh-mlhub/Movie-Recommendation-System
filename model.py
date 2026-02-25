import pandas as pd
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.metrics.pairwise import cosine_similarity
import pickle

# Load dataset
movies = pd.read_csv('movies.csv')

# Clean genres column
movies['genres'] = movies['genres'].str.replace('|', ' ')

# Convert text to numbers
cv = CountVectorizer(max_features=5000, stop_words='english')
vectors = cv.fit_transform(movies['genres']).toarray()

# Calculate similarity
similarity = cosine_similarity(vectors)

# Save processed files
pickle.dump(movies, open('movies.pkl','wb'))
pickle.dump(similarity, open('similarity.pkl','wb'))

print("Model Created Successfully!")