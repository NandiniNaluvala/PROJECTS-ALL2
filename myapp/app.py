import pandas as pd
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.naive_bayes import MultinomialNB
from sklearn.pipeline import Pipeline
import pickle
data={'text':['Python is amazing',"i have model algoithms",
            'debugging is frustrating',"i enjoy learning css"],
    'label':['positive','negative','negative','positive']
}
df=pd.DataFrame(data)
model=Pipeline([('vectorizer',CountVectorizer()),
 ('classifier',MultinomialNB()) ])
model.fit(df['text'],df['label'])
with open('model.pkl',"wb") as f:
    pickle.dump(model,f)
print("model saved as model.pkl")


