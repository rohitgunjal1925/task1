messages = ["Hi", "Welcome to the platform", "OK"]

for msg in messages:
    length = len(msg)
    print("Message:", msg)
    print("Length:", length)
    
    if length > 10:
        print("Long message")
    
    print()   
