from typing import Optional

def validate_order_type(order_type: str) -> str:
    """Validates that the order type is either MARKET or LIMIT."""
    order_type = order_type.strip().upper()
    if order_type not in ["MARKET", "LIMIT"]:
        raise ValueError(f"Invalid order type '{order_type}'. Must be 'MARKET' or 'LIMIT'.")
    return order_type

def validate_side(side: str) -> str:
    """Validates that the order side is either BUY or SELL."""
    side = side.strip().upper()
    if side not in ["BUY", "SELL"]:
        raise ValueError(f"Invalid side '{side}'. Must be 'BUY' or 'SELL'.")
    return side

def validate_quantity(quantity: float) -> float:
    """Validates that the given quantity is a strictly positive float."""
    try:
        qty = float(quantity)
    except (TypeError, ValueError):
        raise ValueError("Quantity must be a valid numeric value.")
    
    if qty <= 0:
        raise ValueError(f"Quantity must be greater than 0. Received: {qty}")
        
    return qty

def validate_price(order_type: str, price: Optional[float] = None) -> Optional[float]:
    """
    Validates the price based on the order type.
    LIMIT orders require a strictly positive float price.
    """
    if order_type == "LIMIT":
        if price is None:
            raise ValueError("A target price must be provided for LIMIT orders.")
        
        try:
            p = float(price)
        except (TypeError, ValueError):
            raise ValueError("Price must be a valid numeric value.")
            
        if p <= 0:
            raise ValueError(f"Price must be greater than 0. Received: {p}")
            
        return p
        
    return price
