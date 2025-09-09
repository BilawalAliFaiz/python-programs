
start_table = int(input("Enter starting table number: "))
end_table = int(input("Enter ending table number: "))
start_mul = int(input("Enter starting multiplier: "))
end_mul = int(input("Enter ending multiplier: "))

for num in range(start_table, end_table + 1):
    print("\nMultiplication Table of", num)
    for i in range(start_mul, end_mul + 1):
        print(num, "x", i, "=", num * i)
