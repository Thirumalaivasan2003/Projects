# 🖐️ Sign Language Recognition using CNN

This project recognizes **American Sign Language (ASL) alphabets** using a Convolutional Neural Network (CNN).  
It uses the [Sign Language MNIST dataset](https://www.kaggle.com/datasets/datamunge/sign-language-mnist).

## 📌 Features
- Preprocesses hand sign images (28x28 grayscale)
- Trains a CNN to classify signs (A–Z, except J & Z)
- Achieves ~90%+ accuracy on test data
- Can predict new uploaded hand sign images
- Easy to run on Google Colab

## 📂 Files
- `Sign_Language_Recognition.ipynb` → Colab notebook with training + evaluation
- `requirements.txt` → Python dependencies

## 🚀 How to Run
1. Open in [Google Colab](https://colab.research.google.com/)
2. Upload dataset CSVs (`sign_mnist_train.csv`, `sign_mnist_test.csv`)
3. Run all cells
4. Try predictions with your own images!

---
