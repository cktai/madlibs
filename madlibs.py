#madlibs.py is a small Mad Libs game. It asks you for some words, then drops them into a fixed story.
#The f before the quote makes this an f-string. Python replaces anything inside {curly braces} with the value of that variable. The \ at the end of line 8 is a line continuation. It lets one long string run onto the next line of code without adding a line break to the text.


adj = input("Adjective: ")
verb1 = input("Verb: ")
verb2 = input("Verb: ")
famous_person = input("Famous person: ")

madlib = f"Computer programming is so {adj}! It makes me so excited all the time because \
I love to {verb1}. Stay hydrated and {verb2} like you are {famous_person}!"

print(madlib)