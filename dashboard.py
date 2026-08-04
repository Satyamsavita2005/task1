import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots
import plotly.dash as dash
from dash import dcc, html, Input, Output

# Load data
df = pd.read_csv('sales_data.csv')
df['Date'] = pd.to_datetime(df['Date'])

app = dash.Dash(__name__)

app.layout = html.Div([
    html.H1("Sales Dashboard - Data Visualization Portfolio", style={'textAlign': 'center'}),
    html.Label("Select Product:"),
    dcc.Dropdown(
        id='product-dropdown',
        options=[{'label': p, 'value': p} for p in df['Product'].unique()],
        value=df['Product'].unique()[0],
        multi=True
    ),
    dcc.Graph(id='sales-bar'),
    dcc.Graph(id='trend-line'),
    html.Div(id='insights')
])

@app.callback(
    [Output('sales-bar', 'figure'),
     Output('trend-line', 'figure'),
     Output('insights', 'children')],
    [Input('product-dropdown', 'value')]
)
def update_charts(selected_products):
    filtered_df = df[df['Product'].isin(selected_products)]
    
    # Bar chart
    bar_fig = px.bar(filtered_df, x='Region', y='Sales', color='Product', barmode='group',
                     title="Sales by Region and Product")
    
    # Line trend
    trend_df = filtered_df.groupby(['Date', 'Product'])['Sales'].sum().reset_index()
    line_fig = px.line(trend_df, x='Date', y='Sales', color='Product',
                       title="Sales Trend Over Time")
    
    # Insights
    insights = []
    top_product = filtered_df.groupby('Product')['Sales'].sum().idxmax()
    insights.append(html.P(f"Top performing product: {top_product}"))
    total_sales = filtered_df['Sales'].sum()
    insights.append(html.P(f"Total sales for selected products: ${total_sales:,.0f}"))
    
    return bar_fig, line_fig, insights

if __name__ == '__main__':
    print("Starting dashboard. Open http://127.0.0.1:8050 in your browser.")
    app.run_server(debug=False, port=8050)
