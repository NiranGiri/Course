#for n in range(1, 8):
  #  if n == 4:
  #      continue        # skip 4​
  #  print(n)
  
while True:
    
    choice = input("hi or exit: ").lower()
    if choice == "exit":
        
        print("Bye!")
        break
    
    elif choice == "hi":
        print("Hello there!")
        
    else:
        print("I don't know that one")