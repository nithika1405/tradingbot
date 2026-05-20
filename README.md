# Binance Futures Testnet Trading Bot

## Features

- Place MARKET orders
- Place LIMIT orders
- BUY and SELL support
- CLI input validation
- Logging support
- Error handling

---

## Setup

### Clone repository

```bash
git clone <your_repo_url>
cd trading_bot
```

### Install dependencies

```bash
pip install -r requirements.txt
```

### Add API Keys

Create `.env`

```env
BINANCE_API_KEY=your_key
BINANCE_API_SECRET=your_secret
```

---

## Run Examples

### MARKET BUY

```bash
python cli.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.001
```

### LIMIT SELL

```bash
python cli.py --symbol BTCUSDT --side SELL --type LIMIT --quantity 0.001 --price 95000
```

---

## Logs

Logs are stored inside:

```text
logs/trading.log
```

---

## Assumptions

- Binance Futures Testnet account is active
- API keys are valid
- Testnet wallet has balance
