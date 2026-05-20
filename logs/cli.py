import argparse

from bot.orders import place_order

from bot.validators import (
    validate_side,
    validate_order_type,
    validate_quantity,
    validate_price
)

def main():

    parser = argparse.ArgumentParser(
        description="Binance Futures Testnet Trading Bot"
    )

    parser.add_argument("--symbol", required=True)
    parser.add_argument("--side", required=True)
    parser.add_argument("--type", required=True)
    parser.add_argument("--quantity", required=True)
    parser.add_argument("--price")

    args = parser.parse_args()

    try:

        symbol = args.symbol.upper()

        side = validate_side(args.side)

        order_type = validate_order_type(args.type)

        quantity = validate_quantity(args.quantity)

        price = validate_price(args.price, order_type)

        print("\n========== ORDER REQUEST ==========")
        print(f"Symbol      : {symbol}")
        print(f"Side        : {side}")
        print(f"Order Type  : {order_type}")
        print(f"Quantity    : {quantity}")

        if price:
            print(f"Price       : {price}")

        print("===================================\n")

        result = place_order(
            symbol,
            side,
            order_type,
            quantity,
            price
        )

        if result["success"]:

            data = result["data"]

            print("✅ ORDER PLACED SUCCESSFULLY\n")

            print("========== ORDER RESPONSE ==========")

            print(f"Order ID      : {data.get('orderId')}")
            print(f"Status        : {data.get('status')}")
            print(f"Executed Qty  : {data.get('executedQty')}")
            print(f"Average Price : {data.get('avgPrice')}")

            print("====================================")

        else:

            print("\n❌ ORDER FAILED")
            print(f"Reason: {result['error']}")

    except Exception as e:

        print(f"\n❌ Validation Error: {e}")

if __name__ == "__main__":
    main()