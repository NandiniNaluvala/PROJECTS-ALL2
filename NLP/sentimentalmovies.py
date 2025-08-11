import nltk
nltk.download('punkt')
nltk.download('punkt_tab') #removing special symbols and split words
nltk.download('stopwords') #remove common english words
nltk.download('wordnet') #convert non grammatical words to gramatical
nltk.download('movie_reviews') #it will download datasets of movie reviews
from nltk.corpus import movie_reviews,stopwords
from nltk.tokenize import word_tokenize
import random
document=[(list(movie_reviews.words(field)),category)
   for category in movie_reviews.categories()
   for field in movie_reviews.fileids(category)]
print(document)