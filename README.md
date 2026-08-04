# Data Visualization Portfolio: Sales Analytics Dashboard

## Overview
This project transforms raw sales data into insightful visuals using **Matplotlib**, **Seaborn**, and **Plotly**. It demonstrates:
- Static charts (bar, line, heatmap) for clear insights.
- Interactive dashboard for exploring data stories.
- Best practices in design for decision-making.

## Data Story
**Raw Data:** Monthly sales of Laptops and Phones across North/South regions (Q1 2024).
- **Key Insights:**
  1. **Laptops dominate sales** (~55% total revenue), growing 28% month-over-month.
  2. **North region leads** (higher avg order value), but South shows faster Phone growth.
  3. **Trend:** Steady upward trajectory, potential for Q2 forecast.
- Visuals reveal patterns hidden in raw CSV, supporting decisions like inventory allocation (prioritize Laptops North).

## Setup & Run
1. Install dependencies (if not done): `pip install pandas matplotlib seaborn plotly dash`
2. Run static visuals: `python visualizations.py` (generates PNGs).
3. Run interactive dashboard: Open `index.html` in browser (no install needed!).
   - Filter by product/region, explore interactive bars/trends/insights dynamically with Chart.js.

## Files
- `sales_data.csv`: Raw data.
- `visualizations.py`: Matplotlib/Seaborn charts.
- `dashboard.py`: Plotly Dash interactive app.
- Generated PNGs: Static portfolio images.

**Portfolio Ready:** Use PNGs/dashboard screenshots for resumes/showcases. Extensible for real datasets!
