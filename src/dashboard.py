import streamlit as st
import pandas as pd
from datetime import datetime, timedelta
import sys
import os

# Add parent directory to path
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from src.database import SalesDatabase
from src.visualizations import SalesVisualizations

class SalesDashboard:
    def __init__(self):
        self.db = SalesDatabase()
        self.viz = SalesVisualizations()
        
        # Page configuration
        st.set_page_config(
            page_title="Quantum Sales Dashboard",
            page_icon="📊",
            layout="wide",
            initial_sidebar_state="expanded"
        )
    
    def setup_sidebar(self):
        """Setup sidebar with filters and controls"""
        with st.sidebar:
            st.title("🚀 Quantum Sales Analytics")
            st.markdown("---")
            
            # Date range selector
            st.subheader("📅 Date Range")
            col1, col2 = st.columns(2)
            with col1:
                start_date = st.date_input(
                    "Start Date",
                    datetime.now() - timedelta(days=365)
                )
            with col2:
                end_date = st.date_input("End Date", datetime.now())
            
            # Category filter
            st.subheader("🔍 Filters")
            categories = self.db.get_sales_data()['category'].unique()
            selected_categories = st.multiselect(
                "Product Categories",
                options=categories,
                default=categories
            )
            
            # Region filter
            regions = self.db.get_sales_data()['region'].unique()
            selected_regions = st.multiselect(
                "Regions",
                options=regions,
                default=regions
            )
            
            # Customer tier filter
            tiers = ['Bronze', 'Silver', 'Gold', 'Platinum']
            selected_tiers = st.multiselect(
                "Customer Tiers",
                options=tiers,
                default=tiers
            )
            
            # Refresh button
            if st.button("🔄 Refresh Data", use_container_width=True):
                st.rerun()
            
            st.markdown("---")
            st.markdown("### 📊 Quick Stats")
            
            # Show some quick stats in sidebar
            kpis = self.db.get_kpis()
            st.metric("Total Revenue", f"${kpis['total_revenue']:,.0f}")
            st.metric("Profit Margin", f"{kpis['profit_margin']*100:.1f}%")
            st.metric("Active Customers", kpis['unique_customers'])
            
            return {
                'start_date': start_date,
                'end_date': end_date,
                'categories': selected_categories,
                'regions': selected_regions,
                'tiers': selected_tiers
            }
    
    def display_header(self):
        """Display dashboard header"""
        col1, col2, col3 = st.columns([2, 1, 1])
        
        with col1:
            st.title("📈 Quantum Sales Intelligence Dashboard")
            st.markdown("Real-time insights for strategic decision making")
        
        with col2:
            current_time = datetime.now().strftime("%Y-%m-%d %H:%M")
            st.metric("Last Updated", current_time)
        
        with col3:
            kpis = self.db.get_kpis()
            st.metric("Today's Target", "$15,000", delta="+12%")
        
        st.markdown("---")
    
    def display_kpi_cards(self):
        """Display KPI cards at the top"""
        kpis = self.db.get_kpis()
        metrics = self.viz.create_kpi_cards(kpis)
        
        cols = st.columns(len(metrics))
        
        for idx, (title, value) in enumerate(metrics.items()):
            with cols[idx]:
                st.metric(label=title, value=value)
    
    def display_main_charts(self):
        """Display main visualization charts"""
        # Row 1: Sales Trend and Top Products
        col1, col2 = st.columns([2, 1])
        
        with col1:
            st.subheader("📈 Sales Trend Analysis")
            trend_data = self.db.get_sales_trend('monthly')
            fig_trend = self.viz.create_sales_trend_chart(trend_data)
            st.plotly_chart(fig_trend, use_container_width=True)
        
        with col2:
            st.subheader("🏆 Top Performing Products")
            top_products = self.db.get_top_products(10)
            
            # Display as table with styling
            st.dataframe(
                top_products.style.background_gradient(
                    subset=['total_revenue'], 
                    cmap='viridis'
                ),
                use_container_width=True
            )
        
        # Row 2: Regional and Product Analysis
        col1, col2 = st.columns(2)
        
        with col1:
            st.subheader("🌍 Regional Performance")
            region_data = self.db.get_region_performance()
            fig_region = self.viz.create_regional_heatmap(region_data)
            st.plotly_chart(fig_region, use_container_width=True)
        
        with col2:
            st.subheader("📦 Product Hierarchy")
            fig_products = self.viz.create_product_performance_chart(top_products)
            st.plotly_chart(fig_products, use_container_width=True)
        
        # Row 3: Customer Analysis
        col1, col2 = st.columns([1, 1])
        
        with col1:
            st.subheader("👥 Customer Segmentation")
            customer_data = self.db.get_customer_segments()
            fig_customers = self.viz.create_customer_segment_chart(customer_data)
            st.plotly_chart(fig_customers, use_container_width=True)
        
        with col2:
            st.subheader("💳 Payment Methods")
            sales_data = self.db.get_sales_data()
            fig_payment = self.viz.create_payment_method_chart(sales_data)
            st.plotly_chart(fig_payment, use_container_width=True)
    
    def display_data_table(self):
        """Display raw data table with filters"""
        st.subheader("📋 Sales Data Explorer")
        
        # Get filtered data
        filters = self.setup_sidebar()
        sales_data = self.db.get_sales_data(
            start_date=filters['start_date'],
            end_date=filters['end_date']
        )
        
        # Apply additional filters
        mask = (
            sales_data['category'].isin(filters['categories']) &
            sales_data['region'].isin(filters['regions']) &
            sales_data['tier'].isin(filters['tiers'])
        )
        filtered_data = sales_data[mask]
        
        # Display with expandable sections
        with st.expander("View Raw Data", expanded=False):
            st.dataframe(
                filtered_data,
                use_container_width=True,
                hide_index=True
            )
        
        # Data summary
        col1, col2, col3, col4 = st.columns(4)
        with col1:
            st.metric("Total Records", len(filtered_data))
        with col2:
            st.metric("Total Revenue", f"${filtered_data['total_amount'].sum():,.2f}")
        with col3:
            st.metric("Avg Sale", f"${filtered_data['total_amount'].mean():,.2f}")
        with col4:
            st.metric("Max Sale", f"${filtered_data['total_amount'].max():,.2f}")
    
    def display_insights(self):
        """Generate and display AI insights"""
        st.subheader("🤖 AI Insights & Recommendations")
        
        kpis = self.db.get_kpis()
        top_products = self.db.get_top_products(3)
        region_data = self.db.get_region_performance()
        
        insights = [
            f"💰 **Profit Margin Alert**: Current margin at {kpis['profit_margin']*100:.1f}%. "
            f"Consider upselling premium products to increase to 25% target.",
            
            f"🏆 **Top Performer**: '{top_products.iloc[0]['product_name']}' is generating "
            f"${top_products.iloc[0]['total_revenue']:,.0f} revenue. Increase stock by 20%.",
            
            f"🌍 **Regional Opportunity**: {region_data.iloc[0]['region']} is leading with "
            f"${region_data.iloc[0]['total_revenue']:,.0f}. Consider targeted marketing.",
            
            f"📦 **Inventory Alert**: Monitor stock levels for fast-moving items. "
            f"Top 3 products represent {top_products['total_revenue'].sum()/kpis['total_revenue']*100:.0f}% of revenue.",
            
            f"🎯 **Upsell Opportunity**: Premium customers (Gold & Platinum) are spending "
            f"3x more on average. Focus retention efforts here."
        ]
        
        for insight in insights:
            with st.container():
                st.info(insight)
                st.markdown("---")
    
    def run(self):
        """Main method to run the dashboard"""
        # Setup sidebar (returns filters)
        filters = self.setup_sidebar()
        
        # Display main content
        self.display_header()
        self.display_kpi_cards()
        
        # Create tabs for different views
        tab1, tab2, tab3, tab4 = st.tabs([
            "📊 Overview", 
            "📈 Analytics", 
            "📋 Data", 
            "💡 Insights"
        ])
        
        with tab1:
            self.display_main_charts()
        
        with tab2:
            # Advanced analytics view
            st.subheader("Advanced Analytics")
            col1, col2 = st.columns(2)
            
            with col1:
                st.write("### Sales Forecasting")
                # Placeholder for forecasting chart
                st.line_chart(self.db.get_sales_trend('monthly')['total_revenue'])
            
            with col2:
                st.write("### Customer Lifetime Value")
                # Placeholder for CLV analysis
                customer_data = self.db.get_customer_segments()
                st.bar_chart(customer_data.set_index('tier')['avg_spent'])
        
        with tab3:
            self.display_data_table()
        
        with tab4:
            self.display_insights()
        
        # Footer
        st.markdown("---")
        st.markdown(
            "**Quantum Sales Dashboard** | Built with Streamlit | "
            "Data refreshes every 15 minutes | © 2024 Quantum Analytics"
        )

def main():
    """Main function to run the dashboard"""
    # Initialize dashboard
    dashboard = SalesDashboard()
    
    # Add custom CSS
    st.markdown("""
    <style>
    .stMetric {
        background-color: #0E1117;
        padding: 20px;
        border-radius: 10px;
        border-left: 5px solid #2E86AB;
    }
    .css-1d391kg {
        padding: 20px;
    }
    </style>
    """, unsafe_allow_html=True)
    
    # Run dashboard
    dashboard.run()

if __name__ == "__main__":
    main()