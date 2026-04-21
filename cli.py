import sys
import argparse
from dotenv import load_dotenv

from rich.console import Console
from rich.table import Table
from rich.text import Text

from bot.validators import validate_order_type, validate_side, validate_quantity, validate_price
from bot.orders import place_order

console = Console()

def main() -> None:
    """Entry point for the Trading CLI."""
    
    # 1. Load environment variables at the application boundary
    load_dotenv()
    
    # 2. Configure CLI arguments
    parser = argparse.ArgumentParser(description="Binance Futures Testnet Trading CLI Bot")
    parser.add_argument("--symbol", type=str, required=True, help="Trading pair symbol (e.g., BTCUSDT)")
    parser.add_argument("--side", type=str, required=True, help="Direction of the trade: BUY or SELL")
    parser.add_argument("--type", dest="order_type", type=str, required=True, help="Type of order: MARKET or LIMIT")
    parser.add_argument("--quantity", type=float, required=True, help="Amount/Quantity to trade")
    parser.add_argument("--price", type=float, required=False, help="Target price (Required for LIMIT orders)")
    
    args = parser.parse_args()
    
    # 3. Validate Inputs and Execute
    try:
        symbol = args.symbol.strip().upper()
        side = validate_side(args.side)
        order_type = validate_order_type(args.order_type)
        quantity = validate_quantity(args.quantity)
        price = validate_price(order_type, args.price)
        
        # Render Order Summary to the User
        table = Table(title="Order Execution Summary", header_style="bold cyan")
        table.add_column("Parameter", justify="right", style="cyan", no_wrap=True)
        table.add_column("Value", style="magenta")
        
        table.add_row("Symbol", symbol)
        table.add_row("Side", side)
        table.add_row("Order Type", order_type)
        table.add_row("Quantity", str(quantity))
        
        if order_type == "LIMIT":
            table.add_row("Price", str(price))
            
        console.print(table)
        
        # Dispatch Order
        console.print("\n[yellow]Executing order on Binance Futures Testnet...[/yellow]")
        response = place_order(symbol, side, order_type, quantity, price)
        
        # Evaluate Response Payload
        if 'error' in response:
            console.print(Text(f"\nFailed to place order: {response['error']}", style="bold red"))
            sys.exit(1) # Return Error Code
        else:
            order_id = response.get('orderId', 'N/A')
            status = response.get('status', 'N/A')
            console.print(Text(f"\nSuccess! Order ID: {order_id} | Status: {status}", style="bold green"))
            sys.exit(0) # Return Success Code
            
    except ValueError as e:
        console.print(Text(f"\nValidation Error: {str(e)}", style="bold red"))
        sys.exit(1)
    except Exception as e:
        console.print(Text(f"\nCritical System Error: {str(e)}", style="bold red"))
        sys.exit(1)

if __name__ == "__main__":
    main()
