#coding:gbk

"""
Large QMT Multi-Factor Quantitative Stock Selection Strategy
Description: Multi-factor comprehensive scoring strategy based on value, growth, quality, and momentum factors
Applicable Period: Daily
Applicable Market: A-Share Full Market
Author: QMT Strategy Generator
Version: 1.0.0
"""

import numpy as np
import pandas as pd
import datetime


# =============================================================================
# Global State Management
# =============================================================================
class GlobalState():
	pass

G = GlobalState()


# =============================================================================
# Strategy Parameters Configuration
# =============================================================================
def init(C):
	"""Initialization function"""
	print("[INIT] ===============================================")
	print("[INIT] Strategy initialization started")
	print(f"[INIT] Stock code: {C.stockcode}, Market: {C.market}")

	# Stock management
	G.stock = C.stockcode + '.' + C.market
	print(f"[INIT] Combined stock identifier: {G.stock}")

	# Multi-factor weight configuration
	G.factor_weights = {
		'pe': 0.15,              # Valuation factor weight
		'pb': 0.10,              # Price-to-book factor weight
		'roe': 0.20,             # Profitability factor weight
		'revenue_growth': 0.15,  # Revenue growth factor weight
		'profit_growth': 0.15,   # Profit growth factor weight
		'momentum': 0.25,        # Momentum factor weight
	}
	print(f"[INIT] Factor weights configured: {G.factor_weights}")

	# Stock selection parameters
	G.max_position = 10          # Maximum number of positions
	G.max_single_weight = 0.15   # Maximum single stock weight 15%
	G.min_market_cap = 50        # Minimum market cap (100M yuan)
	print(f"[INIT] Max positions: {G.max_position}, Max single weight: {G.max_single_weight}")

	# Trading parameters
	G.accountid = "testS"
	G.account_type = "stock"
	print(f"[INIT] Account: {G.accountid}, Account type: {G.account_type}")

	# Momentum factor parameters
	G.momentum_period = 20       # Momentum calculation period (days)
	G.momentum_threshold = 0.05  # Momentum threshold
	print(f"[INIT] Momentum period: {G.momentum_period}, Momentum threshold: {G.momentum_threshold}")

	# Stop loss parameters
	G.stop_loss_ratio = 0.05     # Stop loss ratio 5%
	G.stop_profit_ratio = 0.15   # Take profit ratio 15%
	print(f"[INIT] Stop loss ratio: {G.stop_loss_ratio}, Take profit ratio: {G.stop_profit_ratio}")

	# State initialization
	G.portfolio = {}              # Current portfolio {stock: buy_price}
	G.waiting_list = []           # Duplicate prevention list
	G.sent_orders = set()        # Sent orders set
	print("[INIT] Portfolio and state variables initialized")

	# Stock pool update date
	G.last_rebalance_date = None
	print("[INIT] Last rebalance date: None (not set)")

	print("[INIT] Strategy initialization completed successfully")
	print("[INIT] ===============================================")


# =============================================================================
# Multi-Factor Scoring Module
# =============================================================================
def calculate_factor_scores(C, stocks, bar_date):
	"""
	Calculate multi-factor comprehensive scores

	Parameters:
		C: ContextInfo object
		stocks: Stock list
		bar_date: Current date

	Returns:
		scores: dict {stock: (total_score, factor_details)}
	"""
	print(f"[FACTOR] =============================================")
	print(f"[FACTOR] calculate_factor_scores started")
	print(f"[FACTOR] Input: bar_date={bar_date}, stock_count={len(stocks) if stocks else 0}")

	if not stocks:
		print("[FACTOR] Empty stock list, returning empty scores")
		print(f"[FACTOR] =============================================")
		return {}

	print(f"[FACTOR] Processing {len(stocks)} stocks...")

	scores = {}

	# Get market data
	print(f"[FACTOR] Fetching market data for {len(stocks)} stocks...")
	data = C.get_market_data_ex(
		field_list=['close', 'volume', 'high', 'low', 'open'],
		stock_list=stocks,
		end_time=bar_date,  # bar_date is already in YYYYMMDDHHMMSS format from handlebar
		period='1d',
		count=G.momentum_period + 5,
		subscribe=False
	)
	print(f"[FACTOR] Market data fetched for end_time={bar_date}, received {len(data) if data else 0} records")

	# Debug: check what data we got
	if data:
		for stock in list(data.keys())[:3]:
			print(f"[FACTOR] Debug: stock={stock}, data_len={len(data[stock]) if not data[stock].empty else 'empty'}")

	# Get financial data (simplified, should use real financial database)
	print("[FACTOR] Fetching financial data...")
	financial_data = get_financial_data(stocks)
	print(f"[FACTOR] Financial data fetched for {len(financial_data)} stocks")

	# Process each stock
	processed_count = 0
	skipped_count = 0

	for idx, stock in enumerate(stocks):
		print(f"[FACTOR] Processing stock {idx+1}/{len(stocks)}: {stock}")

		try:
			if stock not in data:
				print(f"[FACTOR] Stock {stock} not in market data, skipping")
				skipped_count += 1
				continue

			df = data[stock]
			if df is None or df.empty or len(df) < G.momentum_period:
				print(f"[FACTOR] Stock {stock} has insufficient data (len={len(df) if df is not None else 'None'}), skipping")
				skipped_count += 1
				continue

			close_list = list(df.iloc[:, 0])
			volume_list = list(df.iloc[:, 1])

			if len(close_list) < G.momentum_period:
				print(f"[FACTOR] Stock {stock} close_list too short ({len(close_list)} < {G.momentum_period}), skipping")
				skipped_count += 1
				continue

			# ----- 1. Momentum Factor -----
			momentum = (close_list[-1] - close_list[-G.momentum_period]) / close_list[-G.momentum_period]
			print(f"[FACTOR] Stock {stock}: momentum={momentum:.4f}")

			# ----- 2. Turnover Rate Factor -----
			avg_volume = np.mean(volume_list[-10:])
			current_volume = volume_list[-1] if volume_list else 0
			print(f"[FACTOR] Stock {stock}: avg_volume={avg_volume:.2f}, current_volume={current_volume:.2f}")

			# ----- 3. Financial Factors (Simplified) -----
			fin = financial_data.get(stock, {})
			pe = fin.get('pe', 0)
			pb = fin.get('pb', 0)
			roe = fin.get('roe', 0)
			revenue_growth = fin.get('revenue_growth', 0)
			profit_growth = fin.get('profit_growth', 0)
			print(f"[FACTOR] Stock {stock}: pe={pe:.2f}, pb={pb:.2f}, roe={roe:.4f}")

			# ----- Factor Scoring -----
			# Momentum factor: higher is better (normalized to 0-100)
			momentum_score = min(100, max(0, (momentum + 0.2) * 250))

			# PE factor: lower is better (assuming reasonable PE range 5-50)
			if pe > 0:
				pe_score = max(0, min(100, (50 - pe) / 45 * 100))
			else:
				pe_score = 50  # Default medium score for missing data

			# PB factor: lower is better (assuming reasonable PB range 0.5-5)
			if pb > 0:
				pb_score = max(0, min(100, (5 - pb) / 4.5 * 100))
			else:
				pb_score = 50

			# ROE factor: higher is better
			roe_score = max(0, min(100, roe * 10))

			# Revenue growth factor: higher is better
			revenue_score = max(0, min(100, (revenue_growth + 0.5) * 100))

			# Profit growth factor: higher is better
			profit_score = max(0, min(100, (profit_growth + 0.5) * 100))

			# ----- Comprehensive Score -----
			total_score = (
				G.factor_weights['pe'] * pe_score +
				G.factor_weights['pb'] * pb_score +
				G.factor_weights['roe'] * roe_score +
				G.factor_weights['revenue_growth'] * revenue_score +
				G.factor_weights['profit_growth'] * profit_score +
				G.factor_weights['momentum'] * momentum_score
			)

			scores[stock] = {
				'total_score': total_score,
				'momentum': momentum,
				'momentum_score': momentum_score,
				'pe_score': pe_score,
				'pb_score': pb_score,
				'roe_score': roe_score,
				'revenue_score': revenue_score,
				'profit_score': profit_score,
			}

			print(f"[FACTOR] Stock {stock}: total_score={total_score:.2f} (momentum={momentum_score:.1f}, roe={roe_score:.1f})")
			processed_count += 1

		except Exception as e:
			print(f"[FACTOR] ERROR processing stock {stock}: {type(e).__name__}: {e}")
			skipped_count += 1
			continue

	print(f"[FACTOR] Scoring completed: {processed_count} processed, {skipped_count} skipped, {len(scores)} successful")
	print(f"[FACTOR] =============================================")

	return scores


def get_financial_data(stocks):
	"""
	Get financial data (simplified version)
	Need to connect to real financial data interface in actual use
	"""
	print(f"[FACTOR] get_financial_data started for {len(stocks)} stocks")

	# Simulated financial data
	financial_data = {}
	np.random.seed(42)

	for idx, stock in enumerate(stocks):
		print(f"[FACTOR] Generating simulated financial data for {stock} ({idx+1}/{len(stocks)})")

		# Simulated data generation
		financial_data[stock] = {
			'pe': np.random.uniform(5, 40),
			'pb': np.random.uniform(0.5, 5),
			'roe': np.random.uniform(0.05, 0.25),
			'revenue_growth': np.random.uniform(-0.3, 0.5),
			'profit_growth': np.random.uniform(-0.3, 0.5),
		}

	print(f"[FACTOR] get_financial_data completed, generated data for {len(financial_data)} stocks")
	return financial_data


def select_top_stocks(C, scores, top_n=10):
	"""
	Select Top N stocks based on comprehensive scores

	Parameters:
		C: ContextInfo object
		scores: Factor scores dict
		top_n: Number of stocks to select

	Returns:
		selected: Selected stock list
	"""
	print(f"[FACTOR] select_top_stocks started")
	print(f"[FACTOR] Input: top_n={top_n}, available scores={len(scores) if scores else 0}")

	if not scores:
		print("[FACTOR] Empty scores dict, returning empty list")
		return []

	# Sort by total score
	print("[FACTOR] Sorting stocks by total score...")
	sorted_stocks = sorted(
		scores.items(),
		key=lambda x: x[1]['total_score'],
		reverse=True
	)
	print(f"[FACTOR] Sorted {len(sorted_stocks)} stocks")

	selected = []
	filtered_count = 0

	for rank, (stock, score_info) in enumerate(sorted_stocks[:top_n * 2]):  # Check more to ensure enough pass filter
		print(f"[FACTOR] Checking stock rank {rank+1}: {stock}, score={score_info['total_score']:.2f}, momentum={score_info['momentum']:.4f}")

		# Filter stocks with weak momentum
		if score_info['momentum'] < G.momentum_threshold:
			print(f"[FACTOR] Stock {stock} filtered out: momentum {score_info['momentum']:.4f} < threshold {G.momentum_threshold}")
			filtered_count += 1
			continue

		selected.append(stock)
		print(f"[FACTOR] Stock {stock} selected, current list size: {len(selected)}")

		if len(selected) >= top_n:
			print(f"[FACTOR] Reached target size {top_n}, stopping selection")
			break

	print(f"[FACTOR] Selection completed: {len(selected)} stocks selected, {filtered_count} filtered by momentum threshold")
	print(f"[FACTOR] Selected stocks: {selected}")

	return selected


# =============================================================================
# Trading Execution Module
# =============================================================================
def get_account_info():
	"""Get account capital information"""
	print("[TRADE] get_account_info started")

	try:
		account = get_trade_detail_data(G.accountid, G.account_type, 'account')
		if account and len(account) > 0:
			available = account[0].m_dAvailable
			total = account[0].m_dBalance if hasattr(account[0], 'm_dBalance') else account[0].m_dAvailable
			print(f"[TRADE] Account info retrieved: available={available:.2f}, total={total:.2f}")
			return {'available': available, 'total': total}

		print("[TRADE] No account data available, returning zero balances")
		return {'available': 0, 'total': 0}

	except Exception as e:
		print(f"[TRADE] ERROR getting account info: {type(e).__name__}: {e}")
		return {'available': 0, 'total': 0}


def get_portfolio():
	"""Get current portfolio"""
	print("[TRADE] get_portfolio started")

	try:
		positions = get_trade_detail_data(G.accountid, G.account_type, 'position')
		portfolio = {}

		if not positions:
			print("[TRADE] No positions found, returning empty portfolio")
			return portfolio

		for pos in positions:
			stock = pos.m_strInstrumentID + '.' + pos.m_strExchangeID
			volume = pos.m_nVolume
			portfolio[stock] = {
				'volume': volume,
				'available': volume,
			}
			print(f"[TRADE] Position found: {stock}, volume={volume}")

		print(f"[TRADE] Portfolio retrieved: {len(portfolio)} positions")
		return portfolio

	except Exception as e:
		print(f"[TRADE] ERROR getting portfolio: {type(e).__name__}: {e}")
		return {}


def place_order(C, stock, order_type, volume, msg=""):
	"""
	Place order function

	Parameters:
		C: ContextInfo object
		stock: Stock code
		order_type: 23 buy / 24 sell
		volume: Quantity
		msg: Remark
	"""
	order_type_str = "Buy" if order_type == 23 else "Sell"
	print(f"[ORDER] place_order started: stock={stock}, type={order_type_str}, volume={volume}, msg={msg}")

	if volume <= 0:
		print(f"[ORDER] Invalid volume {volume}, skipping order")
		return

	# Duplicate check
	order_key = f"{stock}_{order_type}_{msg}"
	if order_key in G.sent_orders:
		print(f"[ORDER] Order already sent (duplicate prevention), key={order_key}")
		return

	print(f"[ORDER] Proceeding with order, order_key={order_key}")

	try:
		# order_type: 23 buy, 24 sell
		# price_type: 5 market price (limit up/down price)
		# quicktrade: 0 effective per bar
		print(f"[ORDER] Calling passorder: order_type={order_type}, stock={stock}, price_type=5, volume={volume}")

		passorder(
			order_type,           # Order type
			1101,                 # Plan type
			G.accountid,          # Account
			stock,                # Stock
			5,                    # Price type (market price)
			-1,                   # Price (use -1 for market price)
			volume,               # Quantity
			msg,                  # Remark
			0,                    # quicktrade
			msg,                  # Order description
			C
		)

		G.sent_orders.add(order_key)
		print(f"[ORDER] Order sent successfully: {order_type_str} {stock} qty={volume}, order_key={order_key}")

	except Exception as e:
		print(f"[ORDER] ERROR placing order: {type(e).__name__}: {e}")


def rebalance_portfolio(C, target_stocks):
	"""
	Portfolio rebalancing

	Parameters:
		C: ContextInfo object
		target_stocks: Target portfolio stock list
	"""
	print(f"[TRADE] rebalance_portfolio started")
	print(f"[TRADE] Target stocks: {target_stocks}")

	# Get account info
	print("[TRADE] Fetching account info...")
	account_info = get_account_info()
	available_cash = account_info['available']
	print(f"[TRADE] Available cash: {available_cash:.2f}")

	# Get current portfolio
	print("[TRADE] Fetching current portfolio...")
	current_portfolio = get_portfolio()
	print(f"[TRADE] Current portfolio has {len(current_portfolio)} positions")

	# Sell stocks not in target pool
	sell_count = 0
	for stock in list(current_portfolio.keys()):
		if stock not in target_stocks and stock in G.portfolio:
			print(f"[TRADE] Stock {stock} not in target pool, selling...")
			pos = current_portfolio.get(stock, {})
			volume = pos.get('volume', 0)

			if volume > 0:
				place_order(C, stock, 24, volume, "Rebalance sell")
				if stock in G.portfolio:
					del G.portfolio[stock]
				sell_count += 1
				print(f"[TRADE] Sell order placed for {stock}, volume={volume}")
			else:
				print(f"[TRADE] Stock {stock} volume is 0, skipping")

	print(f"[TRADE] Sell orders completed, {sell_count} stocks sold")

	# Calculate target position for each stock
	if not target_stocks:
		print("[TRADE] Empty target stocks, skipping buy orders")
		return

	# Allocate available capital
	per_stock_cash = available_cash / len(target_stocks)
	print(f"[TRADE] Allocating {per_stock_cash:.2f} per stock, total target: {len(target_stocks)} stocks")

	# Buy new stocks in target pool
	buy_count = 0
	for idx, stock in enumerate(target_stocks):
		print(f"[TRADE] Checking stock {idx+1}/{len(target_stocks)}: {stock}")

		if stock in G.portfolio:
			print(f"[TRADE] Stock {stock} already in portfolio, skipping")
			continue

		# Get current price
		print(f"[TRADE] Fetching current price for {stock}...")
		try:
			data = C.get_market_data_ex(
				['close'],
				[stock],
				period='1d',
				count=1,
				subscribe=False
			)

			if stock not in data or data[stock].empty:
				print(f"[TRADE] No price data for {stock}, skipping")
				continue

			price = data[stock].iloc[-1, 0]
			volume = int(per_stock_cash / price / 100) * 100

			print(f"[TRADE] Stock {stock}: price={price:.2f}, calculated volume={volume}")

			if volume >= 100:
				place_order(C, stock, 23, volume, "Open position buy")
				G.portfolio[stock] = price
				buy_count += 1
				print(f"[TRADE] Buy order placed for {stock}, volume={volume}")
			else:
				print(f"[TRADE] Stock {stock}: calculated volume {volume} < 100, skipping")

		except Exception as e:
			print(f"[TRADE] ERROR getting price for {stock}: {type(e).__name__}: {e}")

	print(f"[TRADE] Rebalance completed: {buy_count} stocks bought, {sell_count} stocks sold")


def check_stop_loss(C):
	"""
	Stop loss and take profit check
	"""
	print("[TRADE] check_stop_loss started")

	if not G.portfolio:
		print("[TRADE] Portfolio is empty, skipping stop loss check")
		return

	print(f"[TRADE] Checking stop loss for {len(G.portfolio)} stocks in portfolio")

	current_portfolio = get_portfolio()
	stop_loss_count = 0
	take_profit_count = 0

	for stock, buy_price in list(G.portfolio.items()):
		print(f"[TRADE] Checking stock {stock}: buy_price={buy_price:.2f}")

		if stock not in current_portfolio:
			print(f"[TRADE] Stock {stock} not in current portfolio, skipping")
			continue

		try:
			# Get current price
			data = C.get_market_data_ex(
				['close'],
				[stock],
				period='1d',
				count=1,
				subscribe=False
			)

			if stock not in data or data[stock].empty:
				print(f"[TRADE] No price data for {stock}, skipping")
				continue

			current_price = data[stock].iloc[-1, 0]

			# Calculate change ratio
			change_ratio = (current_price - buy_price) / buy_price
			print(f"[TRADE] Stock {stock}: current_price={current_price:.2f}, change_ratio={change_ratio:.4f}")

			# Stop loss check
			if change_ratio <= -G.stop_loss_ratio:
				volume = current_portfolio.get(stock, {}).get('volume', 0)
				print(f"[TRADE] Stop loss triggered for {stock}: change={change_ratio:.4f} <= -{G.stop_loss_ratio}")

				if volume > 0:
					place_order(C, stock, 24, volume, f"Stop loss exit {change_ratio:.2%}")
					del G.portfolio[stock]
					stop_loss_count += 1
					print(f"[TRADE] Stop loss executed for {stock}")

			# Take profit check
			elif change_ratio >= G.stop_profit_ratio:
				volume = current_portfolio.get(stock, {}).get('volume', 0)
				print(f"[TRADE] Take profit triggered for {stock}: change={change_ratio:.4f} >= {G.stop_profit_ratio}")

				if volume > 0:
					place_order(C, stock, 24, volume, f"Take profit exit {change_ratio:.2%}")
					del G.portfolio[stock]
					take_profit_count += 1
					print(f"[TRADE] Take profit executed for {stock}")

			else:
				print(f"[TRADE] Stock {stock}: no stop loss/take profit triggered (change={change_ratio:.4f})")

		except Exception as e:
			print(f"[TRADE] ERROR checking stop loss for {stock}: {type(e).__name__}: {e}")

	print(f"[TRADE] check_stop_loss completed: {stop_loss_count} stop losses, {take_profit_count} take profits")


# =============================================================================
# Main Bar Processing Function
# =============================================================================
def handlebar(C):
	"""Triggered on each bar"""
	print(f"[HANDLEBAR] =============================================")
	print(f"[HANDLEBAR] handlebar triggered")

	# Get current bar time
	bar_date = timetag_to_datetime(C.get_bar_timetag(C.barpos), '%Y%m%d%H%M%S')
	trade_date = bar_date[:8]  # Format: YYYYMMDD

	# Handle both daily and intraday bars
	# Daily bars: bar_date format is YYYYMMDD, time_part is empty
	# Intraday bars: bar_date format is YYYYMMDDHHMMSS, time_part has time
	if len(bar_date) > 8:
		time_part = bar_date[8:]
	else:
		# For daily bars without time, use default values
		time_part = "120000"  # Default to noon for daily bars

	print(f"[HANDLEBAR] Bar date: {bar_date}, trade_date: {trade_date}, time_part: {time_part}")

	# === Detect backtest mode vs live trading ===
	# Backtest mode: runs on historical bars, each bar triggers handlebar once
	# Live mode: runs in real-time, only rebalance at specific time
	is_live_trading = time_part >= '093000' and time_part <= '150000'
	is_closing_time = time_part >= '145000'

	# Determine if we should perform rebalancing
	# For backtest: do once per day when date changes (always rebalance on date change)
	# For live trading: do at closing time (14:50) on same date
	should_rebalance = False

	if G.last_rebalance_date is None:
		# First time running, should do rebalance
		print(f"[HANDLEBAR] First run (last_rebalance_date is None), will rebalance")
		should_rebalance = True
	elif G.last_rebalance_date != trade_date:
		# Date changed since last rebalance, should do rebalance
		print(f"[HANDLEBAR] Date changed: last={G.last_rebalance_date}, current={trade_date}, will rebalance")
		should_rebalance = True
	elif is_live_trading and is_closing_time:
		# Same date but at closing time in live trading, rebalance
		print(f"[HANDLEBAR] Same date at closing time (14:50+), will rebalance")
		should_rebalance = True
	else:
		# Same date, not at closing time - skip for backtest, skip for live
		print(f"[HANDLEBAR] Same date and not at closing time, skipping rebalance")
		should_rebalance = False

	# === Stop loss/take profit check (intraday) ===
	if G.portfolio:
		print(f"[HANDLEBAR] Portfolio has {len(G.portfolio)} positions, checking stop loss/take profit")
		if is_live_trading:
			print(f"[HANDLEBAR] Within trading hours, executing stop loss check")
			check_stop_loss(C)
		else:
			print(f"[HANDLEBAR] Outside trading hours (before 09:30 or after 15:00), skipping stop loss check")
	else:
		print(f"[HANDLEBAR] Portfolio is empty, skipping stop loss check")

	# === Rebalance logic ===
	if not should_rebalance:
		print(f"[HANDLEBAR] Rebalance not needed, returning")
		print(f"[HANDLEBAR] =============================================")
		return

	print(f"[HANDLEBAR] Starting daily rebalance process...")
	print(f"[HANDLEBAR] Last rebalance date: {G.last_rebalance_date}, Current trade date: {trade_date}")

	# Get stock pool (using CSI 300 as example, can be replaced with other sectors)
	print(f"[HANDLEBAR] Fetching stock pool (CSI 300)...")
	try:
		stock_pool = C.get_stock_list_in_sector('沪深300')
		print(f"[HANDLEBAR] Successfully fetched {len(stock_pool)} stocks from CSI 300")
	except Exception as e:
		print(f"[HANDLEBAR] ERROR fetching CSI 300: {type(e).__name__}: {e}")
		print(f"[HANDLEBAR] Falling back to backup stock pool")
		stock_pool = get_backup_stock_pool()
		print(f"[HANDLEBAR] Backup stock pool: {len(stock_pool)} stocks")

	if not stock_pool:
		print("[HANDLEBAR] Stock pool is empty, skipping rebalance")
		print(f"[HANDLEBAR] =============================================")
		return

	print(f"[HANDLEBAR] Candidate stock pool size: {len(stock_pool)}")

	# Calculate multi-factor scores
	print("[HANDLEBAR] Calculating multi-factor scores...")
	scores = calculate_factor_scores(C, stock_pool, bar_date)

	if not scores:
		print("[HANDLEBAR] Factor scoring returned empty, skipping rebalance")
		print(f"[HANDLEBAR] =============================================")
		return

	print(f"[HANDLEBAR] Factor scoring completed, {len(scores)} stocks scored")

	# Select Top N stocks
	print(f"[HANDLEBAR] Selecting top {G.max_position} stocks...")
	target_stocks = select_top_stocks(C, scores, top_n=G.max_position)
	print(f"[HANDLEBAR] Stock selection completed: {len(target_stocks)} stocks selected")
	print(f"[HANDLEBAR] Selected stocks: {target_stocks}")

	# Print score details for top 5
	if target_stocks:
		print("[HANDLEBAR] Top 5 stocks score details:")
		for idx, stock in enumerate(target_stocks[:5]):
			info = scores.get(stock, {})
			print(f"  {idx+1}. {stock}: total={info.get('total_score', 0):.2f}, "
				  f"momentum={info.get('momentum', 0):.2%}, "
				  f"roe_score={info.get('roe_score', 0):.1f}")

	# Execute rebalancing
	print("[HANDLEBAR] Executing portfolio rebalancing...")
	rebalance_portfolio(C, target_stocks)

	# Update rebalance date
	G.last_rebalance_date = trade_date
	print(f"[HANDLEBAR] Updated last_rebalance_date to {trade_date}")
	print(f"[HANDLEBAR] Daily rebalance process completed")
	print(f"[HANDLEBAR] =============================================")


def get_backup_stock_pool():
	"""
	Get backup stock pool (used when sector fetch fails)
	"""
	print("[INIT] get_backup_stock_pool started, generating backup pool")

	# Simulated common stocks
	backup_stocks = [
		'000001.SZ', '000002.SZ', '000004.SZ', '000005.SZ', '000006.SZ',
		'000007.SZ', '000008.SZ', '000009.SZ', '000010.SZ', '600000.SH',
		'600001.SH', '600004.SH', '600005.SH', '600006.SH', '600007.SH',
		'600008.SH', '600009.SH', '600010.SH', '600011.SH', '600012.SH',
	]

	print(f"[INIT] Backup stock pool generated: {len(backup_stocks)} stocks")
	return backup_stocks


# =============================================================================
# Notes
# =============================================================================
"""
Usage Instructions:
1. This strategy is a multi-factor quantitative stock selection strategy for Large QMT platform
2. Factors include: Valuation (PE, PB), Growth (Revenue growth, Profit growth), Quality (ROE), Momentum
3. Stock selection and rebalancing daily at closing (after 14:45)
4. Includes stop loss and take profit mechanisms
5. Please add stocks to market coverage in QMT before use

Parameter Adjustment Suggestions:
- Increase G.momentum_period to filter short-term fluctuations
- Raise G.momentum_threshold to select stronger momentum stocks
- Adjust G.factor_weights to change factor exposure preference
- Reduce G.max_position to concentrate positions, increase to diversify risk

Notes:
- Need to connect to real financial database for PE, PB, ROE data in actual use
- get_financial_data() is a simulated function, needs to be replaced with real data interface
- Use subscribe=False for backtesting, pay attention to duplicate prevention mechanism for live trading

Logging Tags:
- [INIT]: Initialization stage
- [HANDLEBAR]: K-line processing
- [FACTOR]: Factor calculation
- [TRADE]: Trading execution
- [ORDER]: Order status
- [ERROR]: Error information
"""