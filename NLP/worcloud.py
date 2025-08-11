from wordcloud import WordCloud
import matplotlib.pyplot as plt 
text="""Machine Learning,DeepLearning and Natural Language Processing
in are following the better algorithms in AI concepts
Machine Learning,DeepLearning and Natural Language Processing
in are following the better algorithms in AI concepts"""
#creating word cloud
wordcloud = WordCloud(width=800, height=400, background_color='white').generate(text)
#display
plt.figure(figsize=(10,5))
plt.imshow(wordcloud)
plt.show()