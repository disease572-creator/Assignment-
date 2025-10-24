city = input("enter a city name:")
monuents = {"islamabad":"pakistan monument","lahore":"minar e pakistan","karachi":"quaid's mausoleum","pashawar":"bala hisar fort"}
if city in monuents:
  print(f"the monument in {city} is {monuents[city]}.")
else:
  print("monument for this city is not found")