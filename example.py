import re

# check if the word is pural or not 
word = "eats"
if re.match(r"s$",word):
  print("its a pural")
else : 
  print("its not pural ")
