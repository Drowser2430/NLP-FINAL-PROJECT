"""
Data Loader for Investment Agent
Loads and processes the real datasets
"""

import pandas as pd
import numpy as np
from typing import Dict, List, Any
import os

class DataLoader:
    def __init__(self, data_path: str = "data/"):
        self.data_path = data_path
        self.sentiment_data = None
        self.stock_data = None
        self.economic_data = {}
        self.load_all_data()
    
    def load_all_data(self):
        """Load all datasets"""
        print("📊 Loading datasets...")
        
        # Load sentiment data
        sentiment_file = os.path.join(self.data_path, "Sentiment_Stock_data.csv")
        self.sentiment_data = pd.read_csv(sentiment_file)
        print(f"✅ Loaded {len(self.sentiment_data)} sentiment records")
        
        # Load stock data
        stock_file = os.path.join(self.data_path, "all_stocks_5yr.csv")
        self.stock_data = pd.read_csv(stock_file)
        print(f"✅ Loaded {len(self.stock_data)} stock records")
        
        # Load economic data
        economic_files = {
            'gdp': 'gdp_data.csv',
            'cpi': 'cpi_data.csv', 
            'unemployment': 'unemployment_data.csv'
        }
        
        for key, filename in economic_files.items():
            file_path = os.path.join(self.data_path, filename)
            self.economic_data[key] = pd.read_csv(file_path)
            print(f"✅ Loaded {len(self.economic_data[key])} {key} records")
    
    def get_news_sentiment(self, symbol: str = None, count: int = 10) -> List[Dict]:
        """Get news sentiment data"""
        if self.sentiment_data is None:
            return []
        
        # Get random sample or filtered by symbol
        sample = self.sentiment_data.sample(n=min(count, len(self.sentiment_data)))
        
        results = []
        for _, row in sample.iterrows():
            results.append({
                'sentence': row['Sentence'],
                'sentiment': 'positive' if row['Sentiment'] == 1 else 'negative',
                'sentiment_score': row['Sentiment']
            })
        
        return results
    
    def get_stock_prices(self, symbol: str = None, count: int = 10) -> List[Dict]:
        """Get stock price data"""
        if self.stock_data is None:
            return []
        
        # Filter by symbol if provided
        if symbol:
            filtered_data = self.stock_data[self.stock_data['Name'].str.contains(symbol, case=False, na=False)]
            if len(filtered_data) == 0:
                filtered_data = self.stock_data.sample(n=min(count, len(self.stock_data)))
        else:
            filtered_data = self.stock_data.sample(n=min(count, len(self.stock_data)))
        
        results = []
        for _, row in filtered_data.iterrows():
            results.append({
                'date': row['date'],
                'symbol': row['Name'],
                'open': row['open'],
                'high': row['high'],
                'low': row['low'],
                'close': row['close'],
                'volume': row['volume']
            })
        
        return results
    
    def get_economic_indicators(self, indicator_type: str = 'gdp', count: int = 5) -> List[Dict]:
        """Get economic indicator data"""
        if indicator_type not in self.economic_data:
            return []
        
        data = self.economic_data[indicator_type].tail(count)
        
        results = []
        for _, row in data.iterrows():
            results.append({
                'date': row['DATE'],
                'indicator': indicator_type.upper(),
                'value': row.iloc[1]  # Second column has the value
            })
        
        return results

# Test the data loader
if __name__ == "__main__":
    loader = DataLoader()
    
    print("\n🔍 Testing data access:")
    
    # Test sentiment data
    news = loader.get_news_sentiment(count=3)
    print(f"📰 Sample news: {news[0]['sentence'][:50]}...")
    
    # Test stock data
    stocks = loader.get_stock_prices(symbol="AAPL", count=3)
    print(f"📈 Sample stock: {stocks[0] if stocks else 'No AAPL data found'}")
    
    # Test economic data
    gdp = loader.get_economic_indicators('gdp', count=3)
    print(f"📊 Recent GDP: {gdp[-1] if gdp else 'No GDP data'}")
