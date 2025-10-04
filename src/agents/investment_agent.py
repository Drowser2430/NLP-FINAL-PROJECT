import pandas as pd
import numpy as np
from typing import List, Dict, Any
import pickle
import os
import sys
sys.path.append('../../')  # Add parent directory to path
from src.data_handlers.data_loader import DataLoader

class InvestmentAgent:
    def __init__(self):
        print("🤖 Investment Agent initialized!")
    
    def plan_research(self, symbol):
        plan = [
            f"1. Get price data for {symbol}",
            f"2. Analyze news for {symbol}",
            f"3. Check economic factors"
        ]
        print(f"📋 Research plan for {symbol}:")
        for step in plan:
            print(f"   {step}")
        return plan

# Test the agent
if __name__ == "__main__":
    agent = InvestmentAgent()
    agent.plan_research("AAPL")
    print("🎉 Agent test complete!")
