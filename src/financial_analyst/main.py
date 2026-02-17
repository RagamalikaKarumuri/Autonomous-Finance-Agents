import sys
import yfinance as yf
from datetime import datetime
from financial_analyst.crew import FinancialAnalystCrew

def get_ticker(user_input):
    """Normalizes input to a stock ticker."""
    user_input = user_input.strip().upper()
    if len(user_input) <= 5 and user_input.isalpha():
        return user_input
    
    try:
        # Search logic for full names
        ticker = yf.Ticker(user_input)
        return ticker.ticker if ticker.ticker else user_input
    except:
        return user_input

def run():
    print("\n--- 🛡️ Sovereign Financial Intelligence System ---")
    raw_input = input("Enter company name or ticker: ")
    user_stock = get_ticker(raw_input)
    
    print(f"🚀 Starting Multi-Agent Analysis for: {user_stock}...\n")
    
    inputs = {
        'stock_symbol': user_stock,
        'current_year': datetime.now().year,
        'current_date': datetime.now().strftime("%Y-%m-%d")
    }

    try:
        # 🚀 Fix: We store the kickoff result
        crew_output = FinancialAnalystCrew().crew().kickoff(inputs=inputs)
        
        print("\n" + "="*50)
        print("✅ ANALYSIS COMPLETE")
        print("="*50)
        
        # 🛡️ Fix: We only print the raw string to avoid recursion errors
        print(f"\nFINAL RECOMMENDATION:\n{str(crew_output.raw)}")
        print(f"\n📂 Detailed report saved to: final_analysis.md")
        
    except Exception as e:
        print(f"❌ System Error: {str(e)}")

if __name__ == "__main__":
    run()