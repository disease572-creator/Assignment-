for h in range(1,51):
  if h % 3 == 0 and h % 5 == 0:
    print("fizzbuzz")
  elif h % 3 == 0:
    print("fizz")
  elif h % 5 == 0:
    print("buzz")
  else:
    print(h)