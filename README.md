# Binance Futures Trading Bot (Testnet)

## Overview

This project is a simple Python-based trading bot that interacts with the Binance Futures Testnet. It allows users to place MARKET and LIMIT orders using a command-line interface (CLI), while maintaining proper logging and error handling.

---

## Features

* Place MARKET and LIMIT orders
* Supports both BUY and SELL operations
* CLI-based user input
* Logs API requests, responses, and errors
* Structured and readable code

---

## Tech Stack

* Python 3.x
* python-binance
* python-dotenv

---

## Project Structure

```
trading_bot/
│
├── main.py            # Main application (CLI + order execution)
├── .env               # API keys (not to be shared)
├── bot.log            # Log file (auto-generated)
├── requirements.txt   # Dependencies
└── README.md          # Project documentation
```

---

## Setup Instructions

### 1. Clone or Download the Project

```
git clone <your-repo-link>
cd trading_bot
```

### 2. Install Dependencies

```
pip install -r requirements.txt
```

### 3. Configure Environment Variables

Create a `.env` file in the root directory and add:

```
API_KEY=your_api_key_here
API_SECRET=your_api_secret_here
```

> Use Binance Futures **Testnet** API keys only.

---

## How to Run

```
python main.py
```

---

## Example Usage

### MARKET Order

```
BTCUSDT
BUY
MARKET
0.01
```

### LIMIT Order

```
BTCUSDT
BUY
LIMIT
0.01
30000
```

---

## Output

* Displays order summary and response in terminal
* Logs all activity in `bot.log`

---

## Logging

The bot logs:

* Order requests
* API responses
* Errors and exceptions

Example log:

```
Request: BTCUSDT BUY MARKET 0.01
Response: {...}
```

---

## Notes

* This project uses Binance Futures **Testnet** (no real money involved)
* LIMIT orders may remain in `NEW` status until executed
* Ensure valid input format for smooth execution

---

## Future Improvements (Optional)

* Add advanced CLI (menus/prompts)
* Support additional order types (Stop-Limit, OCO)
* Add simple UI
* Refactor into modular structure

---
