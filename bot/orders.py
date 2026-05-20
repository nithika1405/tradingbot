from bot.client import get_client
from bot.logging_config import setup_logger
from binance.exceptions import BinanceAPIException

logger = setup_logger()

client = get_client()

def place_order(symbol, side, order_type, quantity, price=None):

    try:
        logger.info(
            f"Order Request -> Symbol:{symbol}, "
            f"Side:{side}, Type:{order_type}, "
            f"Quantity:{quantity}, Price:{price}"
        )

        if order_type == "MARKET":

            response = client.futures_create_order(
                symbol=symbol,
                side=side,
                type=order_type,
                quantity=quantity
            )

        elif order_type == "LIMIT":

            response = client.futures_create_order(
                symbol=symbol,
                side=side,
                type=order_type,
                quantity=quantity,
                price=price,
                timeInForce="GTC"
            )

        logger.info(f"API Response: {response}")

        return {
            "success": True,
            "data": response
        }

    except BinanceAPIException as e:

        logger.error(f"Binance API Error: {e}")

        return {
            "success": False,
            "error": str(e)
        }

    except Exception as e:

        logger.error(f"Unexpected Error: {e}")

        return {
            "success": False,
            "error": str(e)
        }