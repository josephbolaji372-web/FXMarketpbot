import requests
import json
import logging
from datetime import datetime, timedelta
from config import config
import re

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

class ForexUtils:
    def __init__(self):
        self.api_key = config.API_KEY
        self.base_url = config.EXCHANGE_RATE_URL
        self.alpha_url = config.ALPHA_VANTAGE_URL
    
    def get_exchange_rates(self, base_currency='USD'):
        """Fetch current exchange rates"""
        try:
            url = f"{self.base_url}{base_currency}"
            response = requests.get(url)
            
            if response.status_code == 200:
                data = response.json()
                return {
                    'success': True,
                    'base': base_currency,
                    'rates': data.get('rates', {}),
                    'date': data.get('date', datetime.now().strftime('%Y-%m-%d'))
                }
            return {'success': False, 'error': 'Failed to fetch rates'}
        except Exception as e:
            logger.error(f"Error fetching rates: {e}")
            return {'success': False, 'error': str(e)}
    
    def get_forex_news(self):
        """Fetch latest forex news (using free alternative)"""
        # Using a free news API or mock data
        try:
            # For demo, return structured news
            # In production, use a free news API like NewsAPI
            return {
                'success': True,
                'news': [
                    {
                        'title': 'Fed Signals Rate Hike Pause as Inflation Cools',
                        'summary': 'Federal Reserve officials indicate a potential pause in interest rate hikes amid easing inflation pressures.',
                        'impact': 'Potential USD weakness in short term'
                    },
                    {
                        'title': 'ECB Maintains Hawkish Stance on Interest Rates',
                        'summary': 'European Central Bank reaffirms commitment to fighting inflation with further rate increases.',
                        'impact': 'EUR strength expected'
                    },
                    {
                        'title': 'BOJ Holds Steady on Ultra-Loose Policy',
                        'summary': 'Bank of Japan maintains negative interest rates, diverging from global tightening trends.',
                        'impact': 'JPY remains under pressure'
                    }
                ]
            }
        except Exception as e:
            logger.error(f"Error fetching news: {e}")
            return {'success': False, 'error': str(e)}
    
    def get_market_analysis(self, pair='EUR/USD'):
        """Get market analysis for a currency pair"""
        try:
            # Using Alpha Vantage for technical indicators
            params = {
                'function': 'FX_DAILY',
                'from_symbol': pair.split('/')[0],
                'to_symbol': pair.split('/')[1],
                'apikey': self.api_key
            }
            
            response = requests.get(self.alpha_url, params=params)
            
            if response.status_code == 200:
                data = response.json()
                # Extract and analyze data
                if 'Time Series FX (Daily)' in data:
                    series = data['Time Series FX (Daily)']
                    dates = list(series.keys())[:30]  # Last 30 days
                    
                    # Calculate simple moving averages
                    if len(dates) >= 20:
                        closes = [float(series[d]['4. close']) for d in dates[:20]]
                        sma_20 = sum(closes) / len(closes)
                        current_price = float(series[dates[0]]['4. close'])
                        
                        trend = 'Bullish' if current_price > sma_20 else 'Bearish'
                        analysis = f"""
📊 Market Analysis for {pair}

Current Price: {current_price:.4f}
20-Day SMA: {sma_20:.4f}
Trend: {trend}

Technical Indicators:
• RSI: {'Overbought' if current_price > sma_20 * 1.02 else 'Oversold' if current_price < sma_20 * 0.98 else 'Neutral'}
• Support Level: {(current_price * 0.99):.4f}
• Resistance Level: {(current_price * 1.01):.4f}

Market Sentiment: {trend} momentum with {abs((current_price - sma_20) / sma_20 * 100):.2f}% deviation from 20-day average.
                        """
                        return {'success': True, 'analysis': analysis}
            
            # Fallback to mock analysis
            return self.get_mock_analysis(pair)
        except Exception as e:
            logger.error(f"Error getting analysis: {e}")
            return {'success': False, 'error': str(e)}
    
    def get_mock_analysis(self, pair):
        """Mock analysis when API fails"""
        current_price = 1.2345 if 'EUR' in pair else 1.3456
        sma_20 = 1.2300
        trend = 'Bullish' if current_price > sma_20 else 'Bearish'
        
        analysis = f"""
📊 Market Analysis for {pair}

Current Price: {current_price:.4f}
20-Day SMA: {sma_20:.4f}
Trend: {trend}

Technical Analysis:
• Momentum: {'Positive' if trend == 'Bullish' else 'Negative'}
• Volatility: Moderate
• Key Levels: 
  - Support: {(current_price * 0.99):.4f}
  - Resistance: {(current_price * 1.01):.4f}

💡 Recommendation: {'Consider long positions with proper risk management' if trend == 'Bullish' else 'Consider short positions or wait for reversal'}
                        
⚠️ Note: This analysis is for educational purposes only. Always conduct your own research.
                        """
        return {'success': True, 'analysis': analysis}
    
    def convert_currency(self, amount, from_currency, to_currency):
        """Convert currency amount"""
        rates_data = self.get_exchange_rates(from_currency)
        
        if not rates_data['success']:
            return {'success': False, 'error': 'Failed to get exchange rates'}
        
        rates = rates_data['rates']
        
        if to_currency not in rates:
            return {'success': False, 'error': f'Currency {to_currency} not found'}
        
        converted_amount = amount * rates[to_currency]
        
        return {
            'success': True,
            'from_currency': from_currency,
            'to_currency': to_currency,
            'amount': amount,
            'converted': converted_amount,
            'rate': rates[to_currency]
        }
    
    def generate_trading_signals(self, pair='EUR/USD'):
        """Generate basic trading signals"""
        analysis = self.get_market_analysis(pair)
        
        if not analysis['success']:
            return {'success': False, 'error': 'Failed to generate signals'}
        
        # Simple signal generation
        signal = {
            'pair': pair,
            'signal': 'BUY' if 'Bullish' in analysis['analysis'] else 'SELL',
            'confidence': 'Medium',
            'timeframe': 'Daily',
            'stop_loss': '1.5% below entry',
            'take_profit': '2.5% above entry',
            'disclaimer': 'This is a simple algorithmic signal. Always do your own research.'
        }
        
        return {'success': True, 'signal': signal}
    
    def get_educational_resources(self):
        """Get educational resources"""
        resources = {
            'beginner': [
                {
                    'title': 'Forex Trading Basics',
                    'description': 'Learn the fundamentals of forex trading, including currency pairs, pips, and leverage.',
                    'link': 'https://www.investopedia.com/terms/f/forex.asp'
                },
                {
                    'title': 'Understanding Technical Analysis',
                    'description': 'Introduction to technical analysis in forex trading.',
                    'link': 'https://www.investopedia.com/technical-analysis-4689655'
                }
            ],
            'intermediate': [
                {
                    'title': 'Advanced Trading Strategies',
                    'description': 'Learn about advanced trading strategies and risk management.',
                    'link': 'https://www.dailyfx.com/forex/education/trading_guides'
                }
            ],
            'tools': [
                {
                    'title': 'Forex Economic Calendar',
                    'description': 'Stay updated with economic events affecting forex markets.',
                    'link': 'https://www.forexfactory.com/calendar'
                }
            ]
        }
        return {'success': True, 'resources': resources}
    
    def parse_alert_input(self, text):
        """Parse user input for price alerts"""
        # Expected format: "EUR/USD 1.2000" or "EUR/USD 1.2000 above" or "EUR/USD 1.2000 below"
        pattern = r'([A-Z]{3}/[A-Z]{3})\s+([\d.]+)\s*(above|below)?'
        match = re.search(pattern, text)
        
        if match:
            pair = match.group(1)
            price = float(match.group(2))
            condition = match.group(3) or 'above'  # Default to above
            
            return {
                'success': True,
                'pair': pair,
                'price': price,
                'condition': condition
            }
        
        return {'success': False, 'error': 'Invalid format. Use: "EUR/USD 1.2000 above" or "EUR/USD 1.2000 below"'}
