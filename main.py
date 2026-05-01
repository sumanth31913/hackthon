import os
import pandas as pd

from classifier import classify
from retriever import Retriever
from responder import generate_response
from utils import detect_risk, get_product_area

print("🚀 SCRIPT STARTED")

# Ensure output folder exists
os.makedirs("output", exist_ok=True)

# Clear log file at start
log_path = os.path.join(os.getcwd(), "output", "log.txt")
print("LOG PATH:", log_path)

open(log_path, "w").close()

# Load retriever
retriever = Retriever("data/support_corpus.txt")

def process():
    df = pd.read_csv("input/support_tickets.csv")
    results = []

    print("CSV Loaded Successfully")
    print(df.columns)
    print("Total rows:", len(df))

    for i, row in df.iterrows():
        print(f"Processing row {i+1}")

        try:
            text = str(row["Issue"]).lower()

            request_type, confidence = classify(text)
            risk = detect_risk(text)
            context = retriever.get_context(text)
            product_area = get_product_area(text)

            escalate = risk or confidence < 0.6
            status = "escalated" if escalate else "replied"

        except Exception as e:
            print("ERROR:", e)
            status = "escalated"
            print("Writing to log...")    
            # fallback values
            request_type = "invalid"
            product_area = "general"
            context = "No context available"
            risk = True
            status = "escalated"

        # ✅ ALWAYS WRITE LOG (outside try)
        print(">>> WRITING NOW")
        with open(log_path, "a", encoding="utf-8") as f:
          f.write(f"ROW {i+1}\n")
          f.flush()
        
        # ✅ SAFE response (always runs)
        response = generate_response(context, status == "escalated", request_type)

        results.append({
            "status": status,
            "product_area": product_area,
            "response": response,
            "justification": f"type={request_type}, risk={risk}",
            "request_type": request_type
        })

    pd.DataFrame(results).to_csv("output/output.csv", index=False)

    print("✅ DONE! Check output/output.csv")
    print("Finished processing all issues")
    print(pd.DataFrame(results).head())

# Run
process()