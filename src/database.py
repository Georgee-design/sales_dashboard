import sqlite3
import pandas as pd
from datetime import datetime, timedelta

class SalesDatabase:
    def __init__(self, db_path='data/sales_company.db'):
        self.db_path = db_path
        self.conn = None
    
    def connect(self):
        """Establish database connection"""
        self.conn = sqlite3.connect(self.db_path)
        return self.conn
    
    def close(self):
        """Close database connection"""
        if self.conn:
            self.conn.close()
    
    def get_sales_data(self, start_date=None, end_date=None):
        """Retrieve sales data with optional date filters"""
        query = """
        SELECT 
            s.sale_id,
            s.sale_date,
            p.product_name,
            p.category,
            c.customer_name,
            c.region,
            c.tier,
            e.employee_name,
            s.quantity,
            s.unit_price,
            s.discount,
            s.total_amount,
            s.payment_method
        FROM sales s
        JOIN products p ON s.product_id = p.product_id
        JOIN customers c ON s.customer_id = c.customer_id
        LEFT JOIN employees e ON s.customer_id = e.employee_id
        """
        
        conditions = []
        if start_date:
            conditions.append(f"s.sale_date >= '{start_date}'")
        if end_date:
            conditions.append(f"s.sale_date <= '{end_date}'")
        
        if conditions:
            query += " WHERE " + " AND ".join(conditions)
        
        query += " ORDER BY s.sale_date DESC"
        
        return pd.read_sql_query(query, self.connect())
    
    def get_kpis(self):
        """Calculate key performance indicators"""
        query = """
        SELECT 
            COUNT(DISTINCT s.sale_id) as total_sales,
            SUM(s.total_amount) as total_revenue,
            AVG(s.total_amount) as avg_transaction_value,
            COUNT(DISTINCT s.customer_id) as unique_customers,
            SUM(p.cost_price * s.quantity) as total_cost,
            (SUM(s.total_amount) - SUM(p.cost_price * s.quantity)) as total_profit,
            (SUM(s.total_amount) - SUM(p.cost_price * s.quantity)) / SUM(s.total_amount) as profit_margin
        FROM sales s
        JOIN products p ON s.product_id = p.product_id
        """
        
        return pd.read_sql_query(query, self.connect()).iloc[0]
    
    def get_top_products(self, limit=5):
        """Get top performing products"""
        query = f"""
        SELECT 
            p.product_name,
            p.category,
            SUM(s.quantity) as total_units_sold,
            SUM(s.total_amount) as total_revenue,
            AVG(s.discount) as avg_discount
        FROM sales s
        JOIN products p ON s.product_id = p.product_id
        GROUP BY p.product_id
        ORDER BY total_revenue DESC
        LIMIT {limit}
        """
        
        return pd.read_sql_query(query, self.connect())
    
    def get_sales_trend(self, period='monthly'):
        """Get sales trend over time"""
        if period == 'monthly':
            group_by = "strftime('%Y-%m', s.sale_date)"
        else:  # daily
            group_by = "s.sale_date"
        
        query = f"""
        SELECT 
            {group_by} as period,
            SUM(s.total_amount) as total_revenue,
            SUM(s.quantity) as total_units,
            COUNT(DISTINCT s.customer_id) as unique_customers
        FROM sales s
        GROUP BY {group_by}
        ORDER BY period
        """
        
        return pd.read_sql_query(query, self.connect())
    
    def get_customer_segments(self):
        """Analyze customer segments"""
        query = """
        SELECT 
            c.tier,
            COUNT(DISTINCT s.customer_id) as customer_count,
            SUM(s.total_amount) as total_spent,
            AVG(s.total_amount) as avg_spent,
            MAX(s.sale_date) as last_purchase
        FROM sales s
        JOIN customers c ON s.customer_id = c.customer_id
        GROUP BY c.tier
        ORDER BY total_spent DESC
        """
        
        return pd.read_sql_query(query, self.connect())
    
    def get_region_performance(self):
        """Analyze regional performance"""
        query = """
        SELECT 
            c.region,
            COUNT(s.sale_id) as total_sales,
            SUM(s.total_amount) as total_revenue,
            SUM(s.quantity) as total_units,
            COUNT(DISTINCT s.customer_id) as unique_customers
        FROM sales s
        JOIN customers c ON s.customer_id = c.customer_id
        GROUP BY c.region
        ORDER BY total_revenue DESC
        """
        
        return pd.read_sql_query(query, self.connect())