import os
from binance.client import Client

def get_client() -> Client:
    """
    Initializes and returns the Binance Client configured for the Futures Testnet.
    Expects BINANCE_API_KEY and BINANCE_API_SECRET to be in the environment.
    """
    api_key = os.getenv("BINANCE_API_KEY")
    api_secret = os.getenv("BINANCE_API_SECRET")
    
    if not api_key or not api_secret:
        raise ValueError("Missing Binance API credentials. Please ensure your .env file is loaded and configured.")
        
    # Initialize the client explicitly targeting the Binance Futures Testnet
    return Client(api_key, api_secret, testnet=True)
