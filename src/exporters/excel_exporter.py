import pandas as pd
import os

OUTPUT_DIR = "outputs"
os.makedirs(OUTPUT_DIR, exist_ok=True)

def export_excel(data):
    df = pd.DataFrame(data)
    df.to_excel(os.path.join(OUTPUT_DIR, "output.xlsx"), index=False)