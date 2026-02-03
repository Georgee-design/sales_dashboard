import streamlit as st
import pandas as pd
from datetime import datetime, timedelta
import sys
import os

# Add the parent directory to Python path to allow imports
current_dir = os.path.dirname(os.path.abspath(__file__))
parent_dir = os.path.dirname(current_dir)
sys.path.insert(0, parent_dir)

# Now import from src
try:
    from src.database import SalesDatabase
    from src.visualizations import SalesVisualizations
except ImportError as e:
    st.error(f"Import Error: {e}")
    st.info("Make sure the 'src' folder contains database.py and visualizations.py files")
    # Create placeholder classes for fallback
    class SalesDatabase:
        def get_kpis(self):
            return {'total_revenue': 0, 'total_profit': 0, 'avg_transaction_value': 0, 
                   'unique_customers': 0, 'profit_margin': 0}
    class SalesVisualizations:
        @staticmethod
        def create_kpi_cards(kpi_data):
            return {}

class SalesDashboard:
    def __init__(self):
        try:
            self.db = SalesDatabase()
            self.viz = SalesVisualizations()
        except Exception as e:
            st.error(f"Failed to initialize dashboard: {e}")
            self.db = None
            self.viz = None
        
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
            
            # Refresh button
            if st.button("🔄 Refresh Data", use_container_width=True):
                st.rerun()
            
            st.markdown("---")
            
            # Database status
            st.markdown("### 🗄️ Database Status")
            if self.db:
                try:
                    kpis = self.db.get_kpis()
                    st.success("✅ Database connected")
                    st.metric("Total Revenue", f"${kpis['total_revenue']:,.0f}")
                except:
                    st.error("❌ Database connection failed")
            else:
                st.warning("⚠️ Using demo data")
            
            return {
                'start_date': start_date,
                'end_date': end_date
            }
    
    def display_header(self):
        """Display dashboard header"""
        col1, col2 = st.columns([3, 1])
        
        with col1:
            st.title("📈 Quantum Sales Intelligence Dashboard")
            st.markdown("Real-time insights for strategic decision making")
        
        with col2:
            current_time = datetime.now().strftime("%Y-%m-%d %H:%M")
            st.metric("Last Updated", current_time)
        
        st.markdown("---")
    
    def display_kpi_cards(self):
        """Display KPI cards at the top"""
        if not self.db:
            st.warning("Database not available. Using demo data.")
            # Demo KPI data
            metrics = {
                'Total Revenue': '$18,423.48',
                'Total Profit': '$8,542.31',
                'Avg Transaction': '$256.78',
                'Unique Customers': '8',
                'Profit Margin': '46.3%'
            }
        else:
            try:
                kpis = self.db.get_kpis()
                metrics = {
                    'Total Revenue': f'${kpis["total_revenue"]:,.2f}',
                    'Total Profit': f'${kpis["total_profit"]:,.2f}',
                    'Avg Transaction': f'${kpis["avg_transaction_value"]:,.2f}',
                    'Unique Customers': f'{kpis["unique_customers"]:,}',
                    'Profit Margin': f'{kpis["profit_margin"]*100:.1f}%'
                }
            except Exception as e:
                st.error(f"Error loading KPI data: {e}")
                return
        
        cols = st.columns(len(metrics))
        
        for idx, (title, value) in enumerate(metrics.items()):
            with cols[idx]:
                st.metric(label=title, value=value)
    
    def display_main_charts(self):
        """Display main visualization charts"""
        # Row 1: Sales Trend
        st.subheader("📈 Sales Performance")
        
        if not self.db:
            # Create demo data
            dates = pd.date_range(start='2023-01-01', end='2024-01-01', freq='M')
            demo_data = pd.DataFrame({
                'period': [d.strftime('%Y-%m') for d in dates],
                'total_revenue': [10000 + i*1500 + (i%3)*2000 for i in range(len(dates))],
                'total_units': [50 + i*8 for i in range(len(dates))]
            })
            st.line_chart(demo_data.set_index('period')['total_revenue'])
            st.caption("Demo data - Connect to database for real analytics")
        else:
            try:
                trend_data = self.db.get_sales_trend('monthly')
                st.line_chart(trend_data.set_index('period')['total_revenue'])
            except Exception as e:
                st.error(f"Error loading trend data: {e}")
        
        # Row 2: Product Performance
        col1, col2 = st.columns(2)
        
        with col1:
            st.subheader("🏆 Top Products")
            if self.db:
                try:
                    top_products = self.db.get_top_products(5)
                    st.dataframe(top_products[['product_name', 'total_revenue']], 
                               use_container_width=True)
                except:
                    st.info("Product data will appear here")
            else:
                demo_products = pd.DataFrame({
                    'product_name': ['Quantum Laptop', 'Solar Charger', 'Smart Watch', 
                                    'Bluetooth Headphones', 'Yoga Mat'],
                    'total_revenue': [12999.99, 8999.99, 7499.99, 5999.99, 3499.99]
                })
                st.dataframe(demo_products, use_container_width=True)
        
        with col2:
            st.subheader("🌍 Regional Distribution")
            if self.db:
                try:
                    region_data = self.db.get_region_performance()
                    st.bar_chart(region_data.set_index('region')['total_revenue'])
                except:
                    st.info("Regional data will appear here")
            else:
                # Demo pie chart
                import plotly.graph_objects as go
                fig = go.Figure(data=[go.Pie(
                    labels=['North America', 'Europe', 'Asia'],
                    values=[45, 35, 20],
                    hole=.3
                )])
                st.plotly_chart(fig, use_container_width=True)
    
    def display_data_table(self):
        """Display data table"""
        st.subheader("📋 Sales Data")
        
        if self.db:
            try:
                sales_data = self.db.get_sales_data()
                st.dataframe(sales_data, use_container_width=True)
            except Exception as e:
                st.error(f"Error loading sales data: {e}")
        else:
            # Demo data
            demo_sales = pd.DataFrame({
                'Sale Date': pd.date_range('2023-01-01', periods=10, freq='D'),
                'Product': ['Laptop', 'Charger', 'Headphones'] * 3 + ['Watch'],
                'Customer': ['Customer A', 'Customer B', 'Customer C'] * 3 + ['Customer A'],
                'Amount': [1299.99, 89.99, 199.99, 299.99, 249.99, 79.99, 349.99, 29.99, 49.99, 1299.99],
                'Region': ['North America', 'Europe', 'Asia'] * 3 + ['North America']
            })
            st.dataframe(demo_sales, use_container_width=True)
    
    def run(self):
        """Main method to run the dashboard"""
        # Setup sidebar
        filters = self.setup_sidebar()
        
        # Display main content
        self.display_header()
        self.display_kpi_cards()
        
        # Create tabs
        tab1, tab2, tab3 = st.tabs(["📊 Overview", "📈 Analytics", "📋 Data"])
        
        with tab1:
            self.display_main_charts()
        
        with tab2:
            st.subheader("Advanced Analytics")
            # Placeholder for advanced features
            st.info("""
            **Advanced Analytics Features Coming Soon:**
            - Sales forecasting with machine learning
            - Customer lifetime value prediction
            - Inventory optimization
            - Price elasticity analysis
            """)
        
        with tab3:
            self.display_data_table()
        
        # Footer
        st.markdown("---")
        st.markdown(
            "**Quantum Sales Dashboard** | Built with Streamlit | "
            "© 2024 Quantum Analytics | [Report Issues](https://github.com)"
        )

def main():
    """Main function to run the dashboard"""
    # Add custom CSS for better styling
    st.markdown("""
    <style>
    .main-header {
        font-size: 2.5rem;
        color: #1E3A8A;
        font-weight: 700;
    }
    .metric-container {
        background-color: #F3F4F6;
        padding: 20px;
        border-radius: 10px;
        border-left: 5px solid #3B82F6;
    }
    .stButton button {
        width: 100%;
        background-color: #3B82F6;
        color: white;
        font-weight: bold;
    }
    </style>
    """, unsafe_allow_html=True)
    
    # Initialize and run dashboard
    dashboard = SalesDashboard()
    dashboard.run()

if __name__ == "__main__":
    main()