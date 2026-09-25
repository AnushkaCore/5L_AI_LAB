location = input("Enter position of vacuum cleaner (A/B): ")
status = input("Dirty or Clean: ")

if location == "A" and status == "Dirty":
    print("Clean it")
    print("Move Right")

elif location == "A" and status == "Clean":
    print("Move Right")

elif location == "B" and status == "Dirty":
    print("Clean it")
    print("Move Left")

elif location == "B" and status == "Clean":
    print("Move Left")
