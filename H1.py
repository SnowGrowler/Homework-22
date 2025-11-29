def binary_to_decimal(binary_str):
    try:
        # Convert binary string to decimal integer
        decimal = int(binary_str, 2)
        return decimal
    except ValueError:
        return "Invalid binary number!"

def main():
    binary_str = input("Enter a binary number (e.g., 1011): ")
    result = binary_to_decimal(binary_str)
    print(f"Decimal value: {result}")

if __name__ == "__main__":
    main()