import os
import sys
from pathlib import Path
sys.path.append(str(Path(__file__).resolve().parent.parent))

import streamlit as st
import plotly.express as px
from helpers import predictor
from db import save_prediction

def app():
    st.write("# Plant Leaf Disease Classification")
    st.write("## Upload Image in .jpg format")
    st.write("## Uploaded Image")

    uploaded_image = st.file_uploader(
        "Upload image", type=["jpg"], label_visibility="collapsed"
    )
    if uploaded_image:
        st.image(uploaded_image)

    button = st.button("Classify", key=None)
    if button:
        if uploaded_image is None:
            st.warning("Pehle ek .jpg image upload karo.")
            return

        prediction, predicted_class = predictor.predict(uploaded_image)
        labels = {
            0: "Apple___Apple_scab",
            1: "Apple___Black_rot",
            2: "Apple___Cedar_apple_rust",
            3: "Apple___healthy",
            4: "Blueberry___healthy",
            5: "Cherry_(including_sour)___Powdery_mildew",
            6: "Cherry_(including_sour)___healthy",
            7: "Corn_(maize)___Cercospora_leaf_spot Gray_leaf_spot",
            8: "Corn_(maize)___Common_rust_",
            9: "Corn_(maize)___Northern_Leaf_Blight",
            10: "Corn_(maize)___healthy",
            11: "Grape___Black_rot",
            12: "Grape___Esca_(Black_Measles)",
            13: "Grape___Leaf_blight_(Isariopsis_Leaf_Spot)",
            14: "Grape___healthy",
            15: "Orange___Haunglongbing_(Citrus_greening)",
            16: "Peach___Bacterial_spot",
            17: "Peach___healthy",
            18: "Pepper,_bell___Bacterial_spot",
            19: "Pepper,_bell___healthy",
            20: "Potato___Early_blight",
            21: "Potato___Late_blight",
            22: "Potato___healthy",
            23: "Raspberry___healthy",
            24: "Soybean___healthy",
            25: "Squash___Powdery_mildew",
            26: "Strawberry___Leaf_scorch",
            27: "Strawberry___healthy",
            28: "Tomato___Bacterial_spot",
            29: "Tomato___Early_blight",
            30: "Tomato___Late_blight",
            31: "Tomato___Leaf_Mold",
            32: "Tomato___Septoria_leaf_spot",
            33: "Tomato___Spider_mites Two-spotted_spider_mite",
            34: "Tomato___Target_Spot",
            35: "Tomato___Tomato_Yellow_Leaf_Curl_Virus",
            36: "Tomato___Tomato_mosaic_virus",
            37: "Tomato___healthy",
        }
        classes = []
        prob = []
        for i, j in enumerate(prediction[0], 0):
            classes.append(labels[i].capitalize())
            prob.append(round(j * 100, 2))

        fig = px.bar(x=classes, y=prob, text=prob, color=classes)
        st.plotly_chart(fig)
        save_prediction(classes[prob.index(max(prob))], max(prob))
        
