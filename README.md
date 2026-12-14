# Handwritten Digit Recognition

**FixTon Technologies | AI & ML Internship Project**

## Project Overview

Handwritten Digit Recognition is a machine learning project that identifies handwritten digits from 0 to 9 using an 8 × 8 grayscale image.

The project uses the Scikit-learn Digits dataset to train and test machine learning models and predict digits from uploaded images through a Streamlit web application.

## Features

- Recognizes handwritten digits from 0 to 9.
- Uses an 8 × 8 grayscale image dataset.
- Trains and compares K-Nearest Neighbors (KNN) and Random Forest models.
- Predicts digits from uploaded images.
- Provides a simple web interface using Streamlit.

## Technologies Used

- Python
- Scikit-learn
- NumPy
- Pillow
- Streamlit
- Joblib

## Machine Learning Models

| Model | Accuracy |
|---|---:|
| K-Nearest Neighbors (KNN) | 98.33% |
| Random Forest | 96.11% |

**Selected Model:** K-Nearest Neighbors (KNN)

## Project Structure

```text
Handwritten-Digit-Recognition/
│
├── app.py
├── digit_recognition_model.pkl
├── requirements.txt
└── README.md
```

## Run Locally

1. Clone the repository:

   ```bash
   git clone https://github.com/saniyakhan-1411/handwritten-digit-recognition.git
   ```

2. Open the project folder:

   ```bash
   cd handwritten-digit-recognition
   ```

3. Install the required libraries:

   ```bash
   pip install -r requirements.txt
   ```

4. Run the Streamlit application:

   ```bash
   streamlit run app.py
   ```

## Live Demo

[https://handwritten-digit-recognition-saniya.streamlit.app/](https://handwritten-digit-recognition-saniya.streamlit.app/)

## Internship

This project was developed as part of the **AI & ML Internship at FixTon Technologies** to gain practical experience in machine learning model training, evaluation, and web application deployment.

---

**Developed by:** Saniya Khan
