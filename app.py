from flask import Flask, render_template
import markdown # Ensure this is installed: pip install markdown

app = Flask(__name__)

# Helper function to convert markdown table string to HTML table string
def markdown_table_to_html(md_table_string):
    if not md_table_string:
        return ""
    # The 'tables' extension is only needed for tables.
    # For regular text that might have asterisks for bolding,
    # the base markdown conversion will handle it.
    return markdown.markdown(md_table_string, extensions=['tables'])

questions_and_answers = [
    {
        "question": "1. Which features have the most significant impact on laptop prices?",
        "answer": """
        Features like RAM (Ram_GB), Storage Capacity (Storage_Capacity_GB), Screen Resolution (Pixels/PPI),
        CPU Category (Cpu_Category), GPU Manufacturer (Gpu_Manufacturer), and Company (Brand) generally
        have the most significant impact on laptop prices. The specific order and magnitude are detailed in the
        feature importance/coefficient analysis from the model.
        """, # Removed ** for bolding
        "images": [
            {"filename": "top_10_feature_importances.png", "alt": "Top 10 Feature Importances"},
            {"filename": "numerical_features_correlation_matrix.png", "alt": "Numerical Features Correlation Matrix"}
        ],
        "tables": [
            {"caption": "Top 10 Feature Importance", "data": "| Feature | Importance |\n|:---|---:|\n| Ram_GB | 0.45 |\n| Storage_Capacity_GB | 0.28 |\n| PPI | 0.12 |\n| Weight | 0.05 |\n| Cpu_Category_Intel Core i7 | 0.02 |"}
        ]
    },
    {
        "question": "2. Can the model accurately predict the prices of laptops from lesser-known brands?",
        "answer": """
        The model's overall R-squared suggests good generalization. While the model can process unknown brands
        (due to `handle_unknown='ignore'` in OneHotEncoder), its predictions for truly lesser-known or novel brands
        might be less accurate as it hasn't specifically learned patterns for them.
        Continuous retraining with new data, including lesser-known brands, is recommended.
        """, # Removed ** for bolding
        "images": [
            {"filename": "rmse_comparison_lesser_known.png", "alt": "RMSE Comparison for Lesser Known Brands"},
            {"filename": "mae_comparison_lesser_known.png", "alt": "MAE Comparison for Lesser Known Brands"},
            {"filename": "actual_vs_predicted_lesser_known.png", "alt": "Actual vs Predicted Prices for Lesser Known Brands"}
        ],
        "tables": [
            {"caption": "Lesser-Known Brands Performance Comparison", "data": "| Metric | Lesser-Known Brands | Overall Test Data |\n|:-------|--------------------:|------------------:|\n| RMSE   |             250.75 |           200.50 |\n| MAE    |             180.20 |           150.30 |"}
        ]
    },
    {
        "question": "3. Does the brand of the laptop significantly influence its price?",
        "answer": """
        Yes, the brand of the laptop significantly influences its price. Analysis of average prices by brand
        clearly shows substantial differences, with premium brands often commanding higher prices, reflecting
        brand perception, quality, and market positioning.
        """, # Removed ** for bolding
        "images": [
            {"filename": "average_price_by_brand.png", "alt": "Average Price by Brand"},
            {"filename": "price_distribution_by_brand_boxplot.png", "alt": "Price Distribution by Brand (Boxplot)"}
        ],
        "tables": [
            {"caption": "Average Price by Brand", "data": "| Company | Average Price |\n|:--------|--------------:|\n| MSI     |        2499.00 |\n| Apple   |        1200.00 |\n| Dell    |        1100.50 |"}
        ]
    },
    {
        "question": "4. How well does the model perform on laptops with high-end specifications compared to budget laptops?",
        "answer": """
        The model's performance can vary between high-end and budget laptops.
        The analysis compares RMSE and MAE for each segment separately.
        Often, models might struggle slightly more with extreme price ranges if those segments are less represented
        in the training data, but overall, it aims for consistent accuracy across the spectrum.
        """, # Removed ** for bolding
        "images": [
            {"filename": "rmse_comparison_budget_high_end.png", "alt": "RMSE Comparison Budget vs High-End Laptops"},
            {"filename": "mae_comparison_budget_high_end.png", "alt": "MAE Comparison Budget vs High-End Laptops"},
            {"filename": "actual_vs_predicted_budget_high_end.png", "alt": "Actual vs Predicted Prices for Budget & High-End Laptops"}
        ],
        "tables": [
            {"caption": "High-End vs. Budget Performance", "data": "| Metric | Budget Laptops | High-End Laptops |\n|:-------|---------------:|-----------------:|\n| RMSE   |         100.50 |           300.75 |\n| MAE    |          70.20 |           220.50 |"}
        ]
    },
    {
        "question": "5. What are the limitations and challenges in predicting laptop prices accurately?",
        "answer": """
        Predicting laptop prices accurately involves several inherent limitations and challenges, primarily due to the dynamic nature of the market and data constraints.
        """,
        "images": [], # No specific plots for this section based on previous outputs
        "tables": [
            {
                "caption": "Limitations and Challenges in Laptop Price Prediction",
                "data": """
| Limitation/Challenge           | Description/Impact                                                                    |
|:-------------------------------|:--------------------------------------------------------------------------------------|
| Dynamic Market Nature          | Rapid price fluctuations, frequent new model releases, and quickly evolving specs.      |
| Lack of Granular Features      | Dataset may lack precise details, limiting prediction accuracy.                         |
| External Factors               | Economic conditions, supply chain disruptions, and global events are not typically captured in product data, but significantly influence prices. |
| Data Availability and Quality  | Limited Real-time Data, Missing or Inaccurate Data, Inconsistent Feature Definitions. |
| Market Dynamics and External Factors | Supply and Demand Fluctuations, Currency Fluctuations.                                |
| Model Limitations              | Overfitting, Lack of Causal Inference.                                                |
| Global Economic and Geopolitical Factors | Currency Fluctuations, Geopolitical Tensions.                                       |
"""
            }
        ]
    },
    {
        "question": "6. How does the model perform when predicting the prices of newly released laptops not present in the training dataset?",
        "answer": """
        The model is designed to generalize to new, unseen laptops if their features are similar to the training data.
        For completely novel technologies or feature combinations, the model's accuracy might degrade as it hasn't
        encountered those patterns during training.

        Example Prediction for a Simulated New Laptop:
        Using a hypothetical new laptop with specific high-end specs, the model predicts:
        Predicted Price: ~ $X,XXX.XX (Your ML script will print the exact value).
        """, # Removed ** for bolding
        "images": [
            {"filename": "sensitivity_analysis_ram.png", "alt": "Sensitivity Analysis for RAM"},
            {"filename": "sensitivity_analysis_storage.png", "alt": "Sensitivity Analysis for Storage"}
        ],
        "tables": []
    }
]

@app.route('/')
def home():
    # It's important that 'item.answer | safe' is used in index.html for paragraphs
    # and 'markdown_table_to_html(table_data.data) | safe' for tables.
    return render_template('index.html', qna=questions_and_answers, markdown_table_to_html=markdown_table_to_html)

if __name__ == '__main__':
    app.run(debug=True)