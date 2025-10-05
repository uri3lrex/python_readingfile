# Write code below 💖
import random
from functools import reduce

prefixes = ['Mystic', 'Golden', 'Dark', 'Shadow', 'Silver']
suffixes = ['storm', 'song', 'fire', 'blade', 'whisper']

def create_fantasy_name(list_1, list_2):
  return random.choice(list_1) + ' ' + random.choice(list_2)

def capitalize_suffix(word):
  new = word.capitalize()
  return new

suffix = list(map(capitalize_suffix, suffixes))

# using list comprehension to generate 10 fantasy names

random_names = [create_fantasy_name(prefixes, suffix) for _ in range(10)]
print("Fantasy Names:")
for name in random_names:
    print(name)

def fire_in_name(name):
    return 'Fire' in name

def concatenate_names(name1, name2):
  return name1 + ", " + name2

fired_names = list(filter(fire_in_name, random_names))
print("\nFiltered names with 'Fire':", fired_names)


reduced_names = reduce(concatenate_names, fired_names)

if fired_names:  # check if list is not empty
    reduced_names = reduce(concatenate_names, fired_names)
    print("Concatenated names:", reduced_names)
else:
    print("No names with 'Fire' found.")

