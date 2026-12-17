#1)********************************************************
sentence = "Python is an interesting programming language"
#1.
print("Length of given string is:", len(sentence))
#2.
print("First 10 symbols are:", sentence[:10])  #last symbol is space so it does not appears visibly
#3
print("Last 10 symbols are:", sentence[-10:])
#4
sentence=sentence.replace("interesting", "powerful")
#5 all uppercase:
print(sentence.upper())
#6. all lowercase without changing original sentence. just printing it such a way.
print(sentence.lower())

#2)*******************************************************
name=input("Please enter your name: ")
surname=input("Please enter your surname: ")
age=input("Enter your age: ")
city=input("Enter where do you live: ")
favorite_language=input("Enter your favourite programming language: ")
hobby=input("please enter your hobby: ")

print()
print("="*10, "MY PROFILE", "="*10)
print()

print("Name:", name +" "+ surname)
print("Age:", age )
print("City:", city)
print("Favorite programming language:", favorite_language)
print("Hobby:", hobby)

print()
print("="*32)
#Photo of print also is in the folder .