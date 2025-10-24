g = input("enter a character:")
g_lower = g.lower()
if g_lower in ["a","e","i","o","u"]:
  print(f"{g} is a vowel.")
else:
  print(f"{g} is not a vowel")