#visualization
import matplotlib.pyplot as plt
import os
from PIL import Image

def create_visualizations(category_spend, monthly_spend):

    os.makedirs("outputs", exist_ok=True)

    # ---------------------------
    # 1. CATEGORY PIE CHART
    # ---------------------------
    plt.figure()
    category_spend.plot(kind='pie', autopct='%1.1f%%')
    plt.title("Category-wise Spending")
    plt.ylabel("")
    plt.savefig("outputs/category_pie.png")

    # SHOW FIRST IMAGE
    plt.show()

    # ---------------------------
    # 2. MONTHLY LINE CHART
    # ---------------------------
    plt.figure()
    monthly_spend.plot(kind='line', marker='o')
    plt.title("Monthly Spending Trend")
    plt.xlabel("Month")
    plt.ylabel("Amount")
    plt.savefig("outputs/monthly_trend.png")

    # SHOW SECOND IMAGE
    plt.show()

    # ---------------------------
    # 3. MERGE IMAGES (FOR LINKEDIN)
    # ---------------------------
    img1 = Image.open("outputs/category_pie.png")
    img2 = Image.open("outputs/monthly_trend.png")

    # Resize to same height
    h = min(img1.height, img2.height)
    img1 = img1.resize((int(img1.width * h / img1.height), h))
    img2 = img2.resize((int(img2.width * h / img2.height), h))

    # Merge side-by-side
    merged = Image.new('RGB', (img1.width + img2.width, h))
    merged.paste(img1, (0, 0))
    merged.paste(img2, (img1.width, 0))

    merged.save("outputs/final_combined.png")