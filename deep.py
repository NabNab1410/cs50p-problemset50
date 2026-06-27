Answer = input("What is the Answer to the Great Question of Life, the Universe, and Everything? ")

if Answer.strip() == "42" or Answer.strip().lower() == "forty-two" or Answer.strip().lower() == "forty two":
    print("Yes")
else:
    print("No")

