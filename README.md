# Binance Futures Testnet Trading Bot

A production-ready Python command-line application that places orders on the Binance Futures Testnet (USDT-M). Built with clean architecture, robust error handling, and a beautiful CLI interface using `rich`.

## Architecture
The project follows a modular structure:
- `bot/client.py`: Handles Binance API initialization.
- `bot/validators.py`: Contains pure functions for input validation.
- `bot/orders.py`: Executes the business logic of placing orders.
- `bot/logging_config.py`: Standardized file and console logging.
- `cli.py`: The user-facing command-line interface.

## Setup Instructions

1. **Clone the repository and navigate to the project directory:**
   ```bash
   cd trading_bot
   ```

2. **Create a virtual environment:**
   ```bash
   python -m venv venv
   ```

3. **Activate the virtual environment:**
   - On Windows:
     ```bash
     venv\Scripts\activate
     ```
   - On macOS/Linux:
     ```bash
     source venv/bin/activate
     ```

4. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

## Binance Testnet Configuration

1. Go to the [Binance Futures Testnet](https://testnet.binancefuture.com/) and log in with a Binance account (or create one).
2. Generate your API Key and Secret Key from the API Management section in the Testnet dashboard.
3. Copy `.env.example` to `.env`:
   ```bash
   cp .env.example .env
   ```
4. Paste your API keys into the `.env` file:
   ```
   BINANCE_API_KEY=your_generated_api_key
   BINANCE_API_SECRET=your_generated_api_secret
   ```

## Usage Examples

Run the CLI using `python cli.py` with the required arguments.

### Example 1: Placing a MARKET Order
This will buy 0.01 BTC at the current market price.
```bash
python cli.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.01
```

### Example 2: Placing a LIMIT Order
This will place a limit order to sell 0.05 ETH at $3000.
```bash
python cli.py --symbol ETHUSDT --side SELL --type LIMIT --quantity 0.05 --price 3000
```
