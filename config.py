import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

class Config:
    # Bot Configuration
    BOT_TOKEN = os.getenv('BOT_TOKEN')
    if not BOT_TOKEN:
        raise ValueError("BOT_TOKEN not found in environment variables")
    
    # Free API Keys (Sign up for free keys)
    # 1. ExchangeRate-API: https://app.exchangerate-api.com/sign-up
    # 2. Alpha Vantage: https://www.alphavantage.co/support/#api-key
    API_KEY = os.getenv('API_KEY', 'YOUR_ALPHA_VANTAGE_API_KEY')
    
    # Bot Settings
    ADMIN_IDS = []  # Add admin user IDs here
    
    # Currency pairs
    CURRENCY_PAIRS = [
        'EUR/USD', 'GBP/USD', 'USD/JPY', 'AUD/USD',
        'USD/CHF', 'USD/CAD', 'NZD/USD'
    ]
    
    # Major currencies
    CURRENCIES = ['USD', 'EUR', 'GBP', 'JPY', 'AUD', 'CHF', 'CAD', 'NZD', 'CNY']
    
    # API URLs
    EXCHANGE_RATE_URL = 'https://api.exchangerate-api.com/v4/latest/'
    ALPHA_VANTAGE_URL = 'https://www.alphavantage.co/query'
    
    # Command descriptions
    COMMANDS = {
        'start': 'Start the bot and see welcome message',
        'help': 'Show all available commands',
        'rates': 'Get current exchange rates',
        'analysis': 'Get forex market analysis',
        'alert': 'Set price alert for a currency pair',
        'tools': 'Get trading tools and indicators',
        'education': 'Get educational resources and tips',
        'news': 'Get latest forex news',
        'convert': 'Convert currency amounts',
        'signals': 'Get trading signals',
        'stop': 'Stop all alerts'
    }

config = Config()
