# backend/utils.py
import json
from backend.config import CLASS_INDEX_PATH

# Load class names

# Load class names
def get_class_names():
    """Return a list of class names from the JSON file."""
    with open(CLASS_INDEX_PATH, "r") as f:
        class_indices = json.load(f)
    class_names = list(class_indices.keys())
    return class_names  # return the list so it can be used elsewhere


    # Stage mappings
STAGE_3_TO_STAGE_2 = {
        "A_Foods": "A_Green Waste",
        "B_Animal Dead Body": "A_Green Waste",
        "C_Cardboard": "B_Recyclable Waste",
        "D_Newspaper": "B_Recyclable Waste",
        "E_Paper Cups": "B_Recyclable Waste",
        "F_Papers": "B_Recyclable Waste",
        "G_Brown Glass": "C_Glass",
        "H_Porcelin": "C_Glass",
        "I_Green Glass": "C_Glass",
        "J_White Glass": "C_Glass",
        "K_Beverage Cans": "D_Metal",
        "L_Construction Scrap": "D_Metal",
        "M_Metal Containers": "D_Metal",
        "N_Plastic Bag": "E_Polymer (Petrolium Based)",
        "O_Plastic Bottle": "E_Polymer (Petrolium Based)",
        "Q_Plastic Containers": "E_Polymer (Petrolium Based)",
        "R_Plastic Cups": "E_Polymer (Petrolium Based)",
        "S_Tetra Pak": "E_Polymer (Petrolium Based)",
        "T_Clothes": "F_Leather and Fabric",
        "U_Shoes": "F_Leather and Fabric",
        "V_Gloves": "F_Leather and Fabric",
        "W_Masks": "G_Medical Waste",
        "X_Bandai": "H_E Waste",
        "Y_Medicine and Medicine Strip": "I_Hazardous Waste",
        "Z_A_A_Syringe": "I_Hazardous Waste",
        "Z_A_Diaper": "I_Hazardous Waste",
        "Z_B_Electrical Cables": "H_E Waste",
        "Z_C_Electronic Chips": "H_E Waste",
        "Z_D_Laptops": "H_E Waste",
        "Z_E_Small Appliances": "H_E Waste",
        "Z_F_Smartphones": "H_E Waste",
        "Z_G_Battery": "G_Medical Waste",
        "Z_H_Thermometer": "G_Medical Waste",
        "Z_I_Cigarette Butt": "I_Hazardous Waste",
        "Z_J_Pesticidebottle": "I_Hazardous Waste",
        "Z_K_Spray cans": "I_Hazardous Waste"
    }

STAGE_2_TO_STAGE_1 = {
        "A_Green Waste": "A-Biodegradable",
        "B_Recyclable Waste": "B-Non Biodegradable",
        "C_Glass": "B-Non Biodegradable",
        "D_Metal": "B-Non Biodegradable",
        "E_Polymer (Petrolium Based)": "B-Non Biodegradable",
        "F_Leather and Fabric": "B-Non Biodegradable",
        "G_Medical Waste": "B-Non Biodegradable",
        "H_E Waste": "B-Non Biodegradable",
        "I_Hazardous Waste": "B-Non Biodegradable"
    }
