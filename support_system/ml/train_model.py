import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import Pipeline
import joblib
import pandas as pd

df = pd.read_csv("ml/data.csv")

pipeline = Pipeline([
    ("tfidf", TfidfVectorizer(ngram_range=(1, 2))),
    ("clf", LogisticRegression(max_iter=200)),
])

pipeline.fit(df["text"], df["label"])

joblib.dump(pipeline, "ml/model.joblib")
