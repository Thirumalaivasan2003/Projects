
# 🐦 Twitter Sentiment Analysis (Sentiment140)

This project performs **sentiment analysis** on tweets using the **Sentiment140 dataset**.  
It classifies tweets into **Positive** or **Negative** sentiments and is fully **Google Colab** ready.

## 🚀 Features
- Kaggle download within Colab
- Tweet preprocessing (URLs, mentions, hashtags, punctuation, stopwords)
- TF‑IDF feature extraction
- Logistic Regression baseline
- Metrics: accuracy, precision, recall, F1
- Predict sentiment for custom text

## 📊 Dataset
- **Sentiment140**: https://www.kaggle.com/datasets/kazanova/sentiment140  
- 1.6M tweets labeled as 0 (Negative) or 4 (Positive). We convert 4 → 1.

## 🔧 Setup (Google Colab)
1. Get your Kaggle API token from [Kaggle Settings](https://www.kaggle.com/settings) → download `kaggle.json`.
2. Open the notebook in Colab and **upload `kaggle.json`** when prompted.
3. Run all cells. Optionally adjust `SAMPLE_SIZE` for faster training.

## 🧪 Quick Demo
```
Input:  "I love using this product, it's amazing!" → Output: Positive
Input:  "This is the worst thing ever, so bad!"     → Output: Negative
```

## 🧰 Tech Stack
Python, Pandas, Scikit-learn, NLTK, Matplotlib

## 📁 Structure
```
twitter-sentiment-analysis/
├── Twitter_Sentiment_Analysis.ipynb
├── README.md
└── requirements.txt
```

## ⚙️ Requirements (Colab already has most)
- pandas
- numpy
- scikit-learn
- nltk
- matplotlib
- kaggle
```

