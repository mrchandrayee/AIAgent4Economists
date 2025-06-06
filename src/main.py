"""
Economic Analysis AI Agent - Main Entry Point
"""
import sys
import os
from pathlib import Path

# Add src to path for imports
sys.path.append(str(Path(__file__).parent))

from agent.economic_agent import EconomicAnalysisAgent
from config.settings import Settings
from utils.logger import setup_logger

def main():
    """Main entry point for the Economic Analysis AI Agent"""
    
    # Setup logging
    logger = setup_logger()
    logger.info("Starting Economic Analysis AI Agent...")
    
    # Load configuration
    settings = Settings()
    
    # Initialize the agent
    agent = EconomicAnalysisAgent(settings)
    
    # Start interactive session
    print("🤖 Economic Analysis AI Agent - MVP")
    print("=" * 50)
    print("Welcome! I can help you with economic analysis across countries and years.")
    print("Examples:")
    print("- 'Run analysis on Argentina 2025'")
    print("- 'Compare Brazil and Argentina for 2020'")
    print("- 'Show GDP trends for Mexico from 2015-2020'")
    print("\nType 'quit' to exit, 'help' for more options.")
    print("=" * 50)
    
    while True:
        try:
            user_input = input("\n💬 Your question: ").strip()
            
            if user_input.lower() in ['quit', 'exit', 'q']:
                print("👋 Thank you for using Economic Analysis AI Agent!")
                break
            elif user_input.lower() == 'help':
                agent.show_help()
                continue
            elif not user_input:
                continue
                
            # Process the user's request
            response = agent.process_request(user_input)
            print(f"\n🤖 {response}")
            
        except KeyboardInterrupt:
            print("\n\n👋 Goodbye!")
            break
        except Exception as e:
            logger.error(f"Error processing request: {e}")
            print(f"❌ Sorry, I encountered an error: {e}")

if __name__ == "__main__":
    main()
