def main():
    p = input("Expression: ").split()
    x = float(p[0])
    y = p[1]
    z = float(p[2])
    print(expression(x, y, z))

def expression(x, y, z):
    if y == "+":
        return x + z
    elif y == "-":
        return x - z
    elif y == "*":
        return x * z
    elif y == "/":
        return round(x / z, 1)
    elif y == "%":
        return x % z
    elif y == "^":
        return pow(x, z)

main()
