import random
import string

print("Welcome to Password Picker: ")

adjectives = ['sleepy','Innocent','beautiful','fat','Green','brave','white','proud']
nouns = ['apple','ball','toaster','goat','hammer','duck','panda','dinosaur']

while True:
  
 adjective = random.choice(adjectives)

 noun = random.choice(nouns)

 number = random.randrange(0,100)

 special_char = random.choice(string.punctuation)

 password = adjective + noun + str(number) + special_char

 print("your new password is : "+str(password))

 response = input('Would you like another password? Type Y or N: ')

if response != 'N' :
 quit()