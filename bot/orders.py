from typing import Dict, Any, Optional
import requests
from binance.exceptions import BinanceAPIException, BinanceOrderException

from .client import get_client
from .logging_config import setup_logging

logger = setup_logging()

def place_order(symbol: str, side: str, order_type: str, quantity: float, price: Optional[float] = None) -> Dict[str, Any]:
    """
    Executes an order on the Binance Futures Testnet.
    
    Returns:
        dict: The Binance API response payload on success, or a dict containing an 'error' key on failure.
    """
    try:
        client = get_client()
        
        params: Dict[str, Any] = {
            'symbol': symbol.upper(),
            'side': side.upper(),
            'type': order_type.upper(),
            'quantity': quantity,
        }
        
        if order_type.upper() == 'LIMIT':
            params['price'] = price
            params['timeInForce'] = 'GTC'  # Good Till Canceled
            
        logger.info(f"Initiating {order_type} {side} order for {quantity} {symbol}")
        
        # Use futures_create_order for USDT-M Futures
        response = client.futures_create_order(**params)
        logger.info(f"Order successfully placed. Order ID: {response.get('orderId')}")
        
        return response
        
    except BinanceAPIException as e:
        logger.error(f"Binance API Exception [{e.status_code}]: {e.message}")
        return {'error': e.message}
        
    except BinanceOrderException as e:
        logger.error(f"Binance Order Exception [{e.status_code}]: {e.message}")
        return {'error': e.message}
        
    except requests.exceptions.ConnectionError as e:
        error_msg = "Network Connection Error: Failed to establish a connection to the Binance API. Check bot.log for details."
        logger.error(error_msg)
        logger.debug(f"Detailed connection error: {str(e)}", exc_info=True)
        return {'error': error_msg}
        
    except requests.exceptions.RequestException as e:
        error_msg = "API Request Error: An error occurred while communicating with Binance. Check bot.log for details."
        logger.error(error_msg)
        logger.debug(f"Detailed API request error: {str(e)}", exc_info=True)
        return {'error': error_msg}
        
    except Exception as e:
        # exc_info=True persists the full stack trace inside bot.log for deep debugging
        # Mask the exact error string from the UI to prevent data leakage
        logger.error(f"Unexpected system error: {str(e)}", exc_info=True)
        return {'error': "An internal system error occurred. Check bot.log for full details."}