import random
secret_number = random.randint(1,9)
while True:
  guess = int(input("guess a number between 1 and 9:"))
  if guess == secret_number:
    print("well guessed!")
    break