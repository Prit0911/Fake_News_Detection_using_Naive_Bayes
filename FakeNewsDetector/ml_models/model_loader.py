import joblib
import os

model_path = os.path.join(os.path.dirname(__file__),'fake_news_nb.pkl')

model = joblib.load(model_path)