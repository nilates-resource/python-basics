name=input("What's your name?: ")
age=int(input("How old are you?: "))
allhobbies=input("What are your hobbies? separate them with commas: ")
hobbies=allhobbies.split(",")
person = {
    "name": name,
    "age": age,
    "hobbies": hobbies
}
print(f"Hi, {person['name']}! You are {person['age']} years old. Your hobbies: {', '.join(person['hobbies'])}.")


#The area of a rectangle
def rectangle_area(width,height):
    return width*height
result=rectangle_area(width=5, height=10)
print(f"Area: {result}")

#User phrase
phrase=input("Enter a phrase: ")
acronym="".join([i[0].upper() for i in phrase.split()])
print(f"Acronym: {acronym}")

#longest word
sentence=input("Enter a sentence without punctuation: ")
words=sentence.split()
longestword=max(words, key=len)
print (f"Longest word: {longestword}")

#possible abbreviations
text=input("Enter a line of text: ")
abbreviations=" ".join([i for i in text.split() if i.endswith(".")])
print(f"Abbreviations: {abbreviations}")
