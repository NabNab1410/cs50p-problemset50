C = 300000000

def Main():
    mass = int(input("M: "))
    print("E:", calculated(mass))

def calculated(mass):
    return mass*pow(C,2)

Main()

