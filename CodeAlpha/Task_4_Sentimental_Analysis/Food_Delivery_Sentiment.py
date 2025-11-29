import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from wordcloud import WordCloud
from vaderSentiment.vaderSentiment import SentimentIntensityAnalyzer
from google_play_scraper import reviews, Sort
import warnings
warnings.filterwarnings('ignore')

print("Getting Zomato reviews...")
zomato_data, _ = reviews('com.application.zomato', lang='en', country='in', sort=Sort.NEWEST, count=200)
df_zomato = pd.DataFrame(zomato_data)[['content', 'score']]
df_zomato['app'] = 'Zomato'

print("Getting Swiggy reviews...")
swiggy_data, _ = reviews('in.swiggy.android', lang='en', country='in', sort=Sort.NEWEST, count=200)
df_swiggy = pd.DataFrame(swiggy_data)[['content', 'score']]
df_swiggy['app'] = 'Swiggy'

print("Getting UberEats reviews...")
ubereats_data, _ = reviews('com.ubercab.eats', lang='en', country='us', sort=Sort.NEWEST, count=200)
df_ubereats = pd.DataFrame(ubereats_data)[['content', 'score']]
df_ubereats['app'] = 'UberEats'

df = pd.concat([df_zomato, df_swiggy, df_ubereats], ignore_index=True)
df.columns = ['review', 'rating', 'app']
df = df.dropna()
df = df[df['review'].str.len() > 10]

print(f"Scraped {len(df)} real reviews!")
print("\nAnalyzing sentiments...")

analyzer = SentimentIntensityAnalyzer()

def get_sentiment(text):
    score = analyzer.polarity_scores(str(text))['compound']
    if score >= 0.05:
        return 'Positive'
    elif score <= -0.05:
        return 'Negative'
    else:
        return 'Neutral'

df['sentiment'] = df['review'].apply(get_sentiment)

print("Sentiment analysis complete!")
print("\nSentiment Distribution:")
print(df['sentiment'].value_counts())
print("\nCategorizing issues...")

def get_issue(text):
    text = str(text).lower()
    if any(word in text for word in ['late', 'slow', 'delay', 'hour', 'time']):
        return 'Late Delivery'
    elif any(word in text for word in ['cold', 'temperature']):
        return 'Cold Food'
    elif any(word in text for word in ['wrong', 'missing', 'incorrect']):
        return 'Wrong Order'
    elif any(word in text for word in ['app', 'crash', 'bug', 'error']):
        return 'App Issues'
    elif any(word in text for word in ['rude', 'driver', 'delivery boy']):
        return 'Driver Issues'
    elif any(word in text for word in ['expensive', 'price', 'charge', 'fee']):
        return 'Pricing'
    elif any(word in text for word in ['support', 'refund', 'help']):
        return 'Customer Support'
    elif any(word in text for word in ['great', 'best', 'love', 'amazing']):
        return 'Positive'
    else:
        return 'Other'

df['issue'] = df['review'].apply(get_issue)
print("Categorization complete!")
print("\nCreating visualizations...")

fig, axes = plt.subplots(2, 3, figsize=(15, 10))
fig.suptitle('Food Delivery App Sentiment Analysis', fontsize=16, fontweight='bold')

colors = ['#2ecc71', '#e74c3c', '#95a5a6']
df['sentiment'].value_counts().plot(kind='pie', ax=axes[0,0], autopct='%1.1f%%', colors=colors)
axes[0,0].set_title('Overall Sentiment')
axes[0,0].set_ylabel('')

pd.crosstab(df['app'], df['sentiment']).plot(kind='bar', ax=axes[0,1], color=['#e74c3c', '#95a5a6', '#2ecc71'])
axes[0,1].set_title('Sentiment by App')
axes[0,1].tick_params(axis='x', rotation=0)

df['rating'].value_counts().sort_index().plot(kind='bar', ax=axes[0,2], color=['#e74c3c', '#e67e22', '#f1c40f', '#2ecc71', '#27ae60'])
axes[0,2].set_title('Rating Distribution')
axes[0,2].tick_params(axis='x', rotation=0)

df['issue'].value_counts().head(8).plot(kind='barh', ax=axes[1,0], color='steelblue')
axes[1,0].set_title('Issue Categories')
axes[1,0].invert_yaxis()

df.groupby('app')['rating'].mean().plot(kind='bar', ax=axes[1,1], color=['#3498db', '#e74c3c', '#2ecc71'])
axes[1,1].set_title('Average Rating by App')
axes[1,1].set_ylim(0, 5)
axes[1,1].tick_params(axis='x', rotation=0)

all_text = ' '.join(df['review'].astype(str))
wordcloud = WordCloud(width=400, height=200, background_color='white').generate(all_text)
axes[1,2].imshow(wordcloud)
axes[1,2].axis('off')
axes[1,2].set_title('Common Words')

plt.tight_layout()
plt.savefig('sentiment_dashboard.png', dpi=150)
plt.show()

print("\n" + "="*50)
print("SENTIMENT ANALYSIS REPORT")
print("="*50)

print(f"\nOVERVIEW:")
print(f"   Total Reviews: {len(df)}")
print(f"   Apps: {', '.join(df['app'].unique())}")

print(f"\nSENTIMENT:")
for sent in ['Positive', 'Negative', 'Neutral']:
    count = (df['sentiment'] == sent).sum()
    pct = count / len(df) * 100
    print(f"   {sent}: {count} ({pct:.1f}%)")

print(f"\nAPP RATINGS:")
for app in df['app'].unique():
    avg = df[df['app'] == app]['rating'].mean()
    pos = (df[df['app'] == app]['sentiment'] == 'Positive').mean() * 100
    print(f"   {app}: {avg:.1f}/5, {pos:.0f}% positive")

print(f"\nTOP ISSUES:")
issues = df[df['sentiment']=='Negative']['issue'].value_counts().head(3)
for i, (issue, count) in enumerate(issues.items(), 1):
    print(f"   {i}. {issue}: {count}")

df.to_csv('sentiment_results.csv', index=False)
print("\nData saved to 'sentiment_results.csv'")
print("Chart saved to 'sentiment_dashboard.png'")
print("\nDONE!")