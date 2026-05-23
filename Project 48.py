#This project aims to get a clear understanding of how computers use binary numbers for all operations and how we can convert them to decimals.
def binary_to_decimal(binary_str):
    reversed_binary = binary_str[::-1]
    decimal_total = 0
    
    print(f"Converting Binary: {binary_str}\n")
    print(f"{'Position':<10} | {'Bit':<5} | {'Power of 2':<12} | {'Value added':<12}")
    print("-" * 48)
    
    for position in range(len(reversed_binary)):
        bit = int(reversed_binary[position])
        power_value = 2 ** position
        step_total = bit * power_value
        decimal_total += step_total
        
        print(f"{position:<10} | {bit:<5} | 2^{position:<10} | {step_total:<12}")
        
    print("-" * 48)
    print(f"Final Decimal Result: {decimal_total}")
    return decimal_total
binary_input = "1011"
binary_to_decimal(binary_input)