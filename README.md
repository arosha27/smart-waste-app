

```markdown
# Automated Three-Stage Waste Classification System

## Project Overview
This project is an **Automated Three-Stage Waste Classification System** using a **ResNet50 model** deployed via **FastAPI**.  

The system classifies waste in **three stages**:  

1. **Stage 1** – Broad category classification (e.g., organic, recyclable, hazardous)  
2. **Stage 2** – Subcategory classification (e.g., paper, plastic, metal)  
3. **Stage 3** – Specific type classification (e.g., newspaper, bottle, tin can)  

- **Dataset:** TRICASCADE from [Kaggle](https://www.kaggle.com/)  
- **Model:** ResNet50 pre-trained on ImageNet, fine-tuned on TRICASCADE  
- **Training:** Performed on **GPU using Kaggle notebooks**  
- **Inference:** The trained model is loaded in the FastAPI backend for local predictions  

> **Note:** The dataset is **not required locally**. Train the model on Kaggle, download the trained model, and place it in the `backend/model/` folder.

---

## Folder Structure

```
E:.
│ README.md
│ requirements.txt
│
├───backend
│ │ config.py
│ │ predictor.py
│ │ preprocessing.py
│ │ utils.py
│ │ init.py
│ │
│ ├───metadata
│ │ class_indices.json # Class labels for model
│ │
│ ├───model
│ │ transfer_renset50_model.keras # Trained ResNet50 model
│ │
│ └───pycache # Python cache files
│
├───frontend
│ │ app.py # Frontend FastAPI or Streamlit app
│ │ index.html
│ │ init.py
│ │
│ ├───assets
│ │ script.js
│ │ style.css
│ │
│ └───pycache
│
└───notebook
waste-classification-resnet50-94-accuracy.ipynb # Kaggle training notebook

````

---

## Setup Instructions

### 1. Clone the repository
```bash
git clone <your-repo-url>
cd project-root
````

### 2. Create a virtual environment

**Windows:**

```bash
python -m venv venv
venv\Scripts\activate
```

**Linux/macOS:**

```bash
python3 -m venv venv
source venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

**Example `requirements.txt`:**

```
fastapi
uvicorn
pandas
numpy
scikit-learn
tensorflow
torch
torchvision
Pillow
```

---

## Using the Trained Model

1. **Train the model** on Kaggle using the TRICASCADE dataset (`notebook/waste-classification-resnet50-94-accuracy.ipynb`).
2. **Download the trained model** (`transfer_renset50_model.keras`) and place it in:

```
backend/model/transfer_renset50_model.keras
```

3. The backend will load this model automatically for inference.

---

## Running the FastAPI App

1. Start the backend server:

```bash
uvicorn backend.app:app --reload
```

* `backend.app:app` → `app.py` file in `backend/` folder, `app` is the FastAPI instance
* `--reload` → automatically reloads the server on code changes

2. Open your browser:

```
http://127.0.0.1:8000
```

3. API documentation (Swagger UI):

```
http://127.0.0.1:8000/docs
```

4. Optional ReDoc documentation:

```
http://127.0.0.1:8000/redoc
```

---

## Notes

* Ensure **port 8000** is free before starting the app.

  * **Windows:**

    ```bash
    netstat -ano | findstr :8000
    taskkill /PID <PID_NUMBER> /F
    ```

  * **Linux/macOS:**

    ```bash
    lsof -i :8000
    kill -9 <PID_NUMBER>
    ```

* The project separates **backend**, **frontend**, and **notebook** for clarity:

  * `backend/` → model inference and API logic
  * `frontend/` → user interface
  * `notebook/` → training code and experiments

* The system is fully compatible with a **three-stage waste classification workflow** using ResNet50.

---

## References

* **Dataset:** [TRICASCADE on Kaggle](https://www.kaggle.com/)
* **FastAPI Docs:** [https://fastapi.tiangolo.com](https://fastapi.tiangolo.com)
* **Uvicorn Docs:** [https://www.uvicorn.org](https://www.uvicorn.org)
* **ResNet50 Paper:** [Deep Residual Learning for Image Recognition](https://arxiv.org/abs/1512.03385)

```
































smart_waste_app/
│
├─ frontend/                 
│   ├─ app.py                # Streamlit app (modular imports)
│   └─ assets/               # UI images, icons
│
├─ backend/                  
│   ├─ __init__.py
│   ├─ config.py             # Constants: IMG_SIZE, MODEL_PATH, CLASS_INDEX_PATH
│   ├─ preprocessing.py      # preprocess_image()
│   ├─ predictor.py          # load_model() + predict()
│   ├─ utils.py              # CLASS_NAMES + Stage mapping dicts
│   ├─ model/
│   │   └─ transfer_renset50_model.keras
│   └─ metadata/
│       └─ class_indices.json
│
├─ notebook/
│   └─ waste-classification-resnet50-94-accuracy.ipynb
│
├─ requirements.txt
└─ README.md