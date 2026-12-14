import streamlit as st
import joblib
import numpy as np
from PIL import Image
from sklearn.datasets import load_digits

# Load the trained model
model = joblib.load("digit_recognition_model.pkl")

# Load sample dataset for image format reference
digits = load_digits()

# Web app title
st.title("Handwritten Digit Recognition")

st.write("Upload an image of a handwritten digit from 0 to 9.")

# Upload image
uploaded_file = st.file_uploader(
    "Choose a digit image",
    type=["png", "jpg", "jpeg"]
)

if uploaded_file is not None:
    image = Image.open(uploaded_file).convert("L")

    st.image(image, caption="Uploaded Image")

    if st.button("Predict Digit"):
        image = image.resize((8, 8))

        image_array = np.array(image)

        # Convert image pixels to the format used by sklearn Digits
        image_array = 16 - (image_array / 255 * 16)

        image_array = image_array.flatten().reshape(1, -1)

        prediction = model.predict(image_array)

        st.success(f"Predicted Digit: {prediction[0]}")
