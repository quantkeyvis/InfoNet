async def initialize(context):
    aapl = await context.symbol("AAPL")
    msft = await context.symbol("MSFT")
    googl = await context.symbol("GOOGL")
    amzn = await context.symbol("AMZN")
    meta = await context.symbol("META")
    tsla = await context.symbol("TSLA")
    nvda = await context.symbol("NVDA")
    amd = await context.symbol("AMD")
    intc = await context.symbol("INTC")
    adbe = await context.symbol("ADBE")
    context.assets = [aapl, msft, googl, amzn, meta, tsla, nvda, amd, intc, adbe]
    context.window = 200
    context.adjustment_factor = 1.0
    context.last_update_month = None
async def handle_data(context, data):
    for asset in context.assets:
        hist = await data.history(assets=[asset], fields=["close"], bar_count=context.window)
        closes = hist["close"].to_numpy()
        if len(closes) < 200:
            continue
        current_date = hist["date"][-1]
        month = current_date.month
        if month in (1, 4, 7, 10) and context.last_update_month != month:
            context.adjustment_factor = 1.0
            context.last_update_month = month
        sma50 = talib.SMA(closes, timeperiod=50)[-1]
        sma200 = talib.SMA(closes, timeperiod=200)[-1]
        adjusted = sma200 * context.adjustment_factor
        pos = getattr(context.portfolio.positions.get(asset, 0), "amount", 0)
        if sma50 > adjusted * 1.01 and pos == 0:
            await context.order_target_percent(asset=asset, target=0.1, style=MarketOrder())
        elif sma50 < adjusted * 0.99 and pos > 0:
            await context.order_target_percent(asset=asset, target=0.0, style=MarketOrder())