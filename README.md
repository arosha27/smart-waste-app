

# ♻️ Automated Three-Stage Waste Classification System

An end-to-end Deep Learning–based waste classification system built using **ResNet50** and deployed with **FastAPI**. This project implements a **three-stage hierarchical classification pipeline** for real-world smart waste management.

---

## 🔹 Project Overview

The system classifies waste progressively in **three stages**:

**Stage 1 – Binary Classification**  
- A-Biodegradable  
- B-Non Biodegradable  

**Stage 2 – Category-Level Classification (9 categories)**  
- A_Green Waste  
- B_Recyclable Waste  
- C_Glass  
- D_Metal  
- E_Polymer (Petroleum Based)  
- F_Leather and Fabric  
- G_Medical Waste  
- H_E Waste  
- I_Hazardous Waste  

**Stage 3 – Fine-Grained Classification (36 classes)**  
- A_Foods  
- B_Animal Dead Body  
- C_Cardboard  
- D_Newspaper  
- E_Paper Cups  
- F_Papers  
- G_Brown Glass  
- H_Porcelin  
- I_Green Glass  
- J_White Glass  
- K_Beverage Cans  
- L_Construction Scrap  
- M_Metal Containers  
- N_Plastic Bag  
- O_Plastic Bottle  
- Q_Plastic Containers  
- R_Plastic Cups  
- S_Tetra Pak  
- T_Clothes  
- U_Shoes  
- V_Gloves  
- W_Masks  
- X_Bandai  
- Y_Medicine and Medicine Strip  
- Z_A_A_Syringe  
- Z_A_Diaper  
- Z_B_Electrical Cables  
- Z_C_Electronic Chips  
- Z_D_Laptops  
- Z_E_Small Appliances  
- Z_F_Smartphones  
- Z_G_Battery  
- Z_H_Thermometer  
- Z_I_Cigarette Butt  
- Z_J_Pesticidebottle  
- Z_K_Spray cans  

**Model Details:**  
- **Architecture:** ResNet50 (pre-trained on ImageNet)  
- **Dataset:** TRICASCADE (Kaggle)  
- **Accuracy:** 94% (11 epochs)  
- **Deployment:** FastAPI backend with prediction endpoints  

> ⚠️ Note: The dataset is **not required locally**. You can train on Kaggle and download the model.

---

## 🔹 Project Folder Structure

```
smart_waste_app/
│
├── frontend/
│ ├── app.py # Streamlit or FastAPI frontend
│ └── assets/ # CSS, JS, images
│
├── backend/
│ ├── init.py
│ ├── config.py # Constants (IMG_SIZE, MODEL_PATH)
│ ├── preprocessing.py # preprocess_image()
│ ├── predictor.py # load_model() + predict()
│ ├── utils.py # Stage mappings & class labels
│ │
│ ├── model/
│ │ └── transfer_resnet50_model.keras
│ │
│ └── metadata/
│ └── class_indices.json
│
├── notebook/
│ └── waste-classification-resnet50-94-accuracy.ipynb
│
├── requirements.txt
└── README.md
```


---

## 🔹 Setup & Run Instructions

# 1️⃣ Clone the repository
git clone https://github.com/your-username/smart-waste-app.git

cd smart-waste-app

# 2️⃣ Create & activate virtual environment
# Windows
python -m venv venv

venv\Scripts\activate

# Linux/macOS
python3 -m venv venv

source venv/bin/activate

# 3️⃣ Install dependencies
pip install --upgrade pip

pip install fastapi uvicorn pandas numpy scikit-learn tensorflow Pillow streamlit

# 4️⃣ Prepare trained model
# Train on Kaggle (optional), download the model and place in
:
backend/model/transfer_resnet50_model.keras

# 5️⃣ Run backend FastAPI server
uvicorn backend.app:app --reload

# Access in browser:
### http://127.0.0.1:8000       -> API root

### http://127.0.0.1:8000/docs  -> Swagger UI

### http://127.0.0.1:8000/redoc -> ReDoc

# 6️⃣ Run frontend (Streamlit)
streamlit run frontend/app.py.txt
