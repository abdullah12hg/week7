from food_order import calculate_total


def main():
    try:
        price = float(input("Price (RM): "))
        quantity = int(input("Quantity: "))
    except ValueError:
        print("Invalid input. Price and quantity must be numbers.")
        return

    total = calculate_total(price, quantity)

    if isinstance(total, str):
        print(f"Order failed: {total}")
    else:
        print(f"Total Payment = RM {total:.2f}")


if __name__ == "__main__":
    main()''