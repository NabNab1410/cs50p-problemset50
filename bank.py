x = input("Greeting: ")

if x.strip().lower().capitalize().startswith("Hello") or x.strip().lower().capitalize().startswith("Hello,"):
    print("$0")
elif x.lower().capitalize().startswith("H"):
    print("$20")
else:
    print("$100")

