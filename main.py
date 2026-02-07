"""Main entry point for Stock Analysis Crew."""

import os
import sys
from datetime import datetime
from dotenv import load_dotenv


def run():
    """Run the stock analysis crew."""
    # Load environment variables from .env file
    load_dotenv()

    # Validate required environment variable
    if not os.environ.get('GROQ_API_KEY'):
        print("\n" + "=" * 60)
        print("ERROR: GROQ_API_KEY environment variable is not set.")
        print("=" * 60)
        print("\nSetup instructions:")
        print("1. Copy .env.example to .env:")
        print("   cp .env.example .env")
        print("2. Get your free API key at: https://console.groq.com/keys")
        print("3. Add your key to the .env file:")
        print("   GROQ_API_KEY=gsk_your_actual_key_here")
        sys.exit(1)

    # Get ticker symbol from user
    print("\n" + "=" * 60)
    print("  Stock Analysis Crew - AI-Powered Stock Analysis")
    print("=" * 60)
    ticker = input("\nEnter stock ticker symbol (e.g., AAPL, MSFT, TSLA): ").strip().upper()

    if not ticker:
        print("Error: No ticker symbol provided.")
        sys.exit(1)

    print(f"\nStarting comprehensive analysis for {ticker}...")
    print("4 AI agents will analyze price, fundamentals, news, and provide a recommendation.")
    print("This may take a few minutes.\n")
    print("=" * 60)

    # Import here to avoid import errors before env validation
    from crew import StockAnalysisCrew

    try:
        # Initialize and run the crew
        crew_instance = StockAnalysisCrew()
        result = crew_instance.crew().kickoff(inputs={"ticker": ticker})

        print("\n" + "=" * 60)
        print("  Analysis Complete!")
        print("=" * 60)

        # Save the result to a markdown file
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        filename = f"stock_analysis_{ticker}_{timestamp}.md"

        with open(filename, 'w') as f:
            f.write(f"# Stock Analysis Report: {ticker}\n")
            f.write(f"*Generated on {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}*\n\n")
            f.write(str(result))

        print(f"\nReport saved to: {filename}")
        print(f"\n{'=' * 60}")
        print("  Final Report")
        print(f"{'=' * 60}\n")
        print(str(result))

    except Exception as e:
        print(f"\nError during analysis: {str(e)}")
        print("\nTroubleshooting tips:")
        print("1. Check that your GROQ_API_KEY is valid at https://console.groq.com/keys")
        print("2. Ensure you have internet connectivity for yfinance data")
        print("3. Verify the ticker symbol is valid (e.g., AAPL, MSFT, TSLA)")
        print("4. If rate limited by Groq, wait 60 seconds and try again")
        print("5. If yfinance errors occur, Yahoo Finance may be temporarily unavailable")
        sys.exit(1)


if __name__ == "__main__":
    run()
