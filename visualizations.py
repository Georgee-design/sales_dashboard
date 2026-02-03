import plotly.graph_objects as go
import plotly.express as px
import pandas as pd
import numpy as np
from datetime import datetime

class SalesVisualizations:
    @staticmethod
    def create_kpi_cards(kpi_data):
        """Create KPI cards for the dashboard"""
        cards = []
        
        metrics = {
            'Total Revenue': f'${kpi_data["total_revenue"]:,.2f}',
            'Total Profit': f'${kpi_data["total_profit"]:,.2f}',
            'Avg Transaction': f'${kpi_data["avg_transaction_value"]:,.2f}',
            'Unique Customers': f'{kpi_data["unique_customers"]:,}',
            'Profit Margin': f'{kpi_data["profit_margin"]*100:.1f}%'
        }
        
        return metrics
    
    @staticmethod
    def create_sales_trend_chart(df):
        """Create sales trend chart"""
        fig = go.Figure()
        
        fig.add_trace(go.Scatter(
            x=df['period'],
            y=df['total_revenue'],
            mode='lines+markers',
            name='Revenue',
            line=dict(color='#2E86AB', width=3),
            marker=dict(size=8)
        ))
        
        fig.add_trace(go.Bar(
            x=df['period'],
            y=df['total_units'],
            name='Units Sold',
            yaxis='y2',
            marker_color='#A23B72',
            opacity=0.6
        ))
        
        fig.update_layout(
            title='Sales Trend Over Time',
            xaxis_title='Period',
            yaxis_title='Revenue ($)',
            yaxis2=dict(
                title='Units Sold',
                overlaying='y',
                side='right'
            ),
            hovermode='x unified',
            template='plotly_white',
            height=400
        )
        
        return fig
    
    @staticmethod
    def create_product_performance_chart(df):
        """Create product performance chart"""
        fig = px.treemap(
            df,
            path=[px.Constant("All Products"), 'category', 'product_name'],
            values='total_revenue',
            color='total_units_sold',
            hover_data=['avg_discount'],
            color_continuous_scale='Viridis',
            title='Product Performance Hierarchy'
        )
        
        fig.update_layout(height=400)
        return fig
    
    @staticmethod
    def create_regional_heatmap(df):
        """Create regional performance heatmap"""
        fig = go.Figure(data=go.Choropleth(
            locations=df['region'],
            z=df['total_revenue'].astype(float),
            locationmode='world',
            colorscale='Plasma',
            text=df['region'],
            marker_line_color='white',
            colorbar_title="Revenue ($)"
        ))
        
        fig.update_layout(
            title='Regional Revenue Distribution',
            geo=dict(
                showframe=False,
                showcoastlines=True,
                projection_type='equirectangular'
            ),
            height=400
        )
        
        return fig
    
    @staticmethod
    def create_customer_segment_chart(df):
        """Create customer segment analysis chart"""
        fig = px.sunburst(
            df,
            path=['tier'],
            values='total_spent',
            color='customer_count',
            hover_data=['avg_spent'],
            title='Customer Segmentation by Tier'
        )
        
        fig.update_layout(height=400)
        return fig
    
    @staticmethod
    def create_payment_method_chart(df):
        """Create payment method distribution chart"""
        payment_counts = df['payment_method'].value_counts()
        
        fig = px.pie(
            values=payment_counts.values,
            names=payment_counts.index,
            title='Payment Method Distribution',
            hole=0.4,
            color_discrete_sequence=px.colors.sequential.RdBu
        )
        
        fig.update_layout(height=350)
        return fig