import random
name = input("Hello there... What's your name? ")
print("Hi ", name, ", I'm thinking of a number between 1 and 100. Can you guess it? You have 7 tries...")
x = random.randint(1,100)
if x%2==0:
    print("The number is even...")
else:
    print("The number is odd...")
count = 0
while True:
    g1 = int(input("Guess: "))
    if g1%2==0 and x%2!=0:
        print("The number I'm thinking of is odd!")
    elif g1%2!=0 and x%2==0:
        print("The number I'm thinking of is even!")
    count +=1
    if count>=7:
        print("You have no more tries left. Game over.")
        break
    else:
        if g1>x:
            print("Your guess is too high! You have ", 7-count, " guesses left!")
        elif g1<x:
            print("Your guess is too low! You have ", 7-count, " guesses left!")
        elif g1==x:
            print("Thats the number! You got it in ", count, " guesses!")
            break
        elif g1>100 or g1<1:
            print("The range is between 1 to 100!")


        


