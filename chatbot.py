print("Hi! My name is Asef! Welcome to Hendrickson High School! What is your name?")
name = input("What is your name? ")
grade = input(f"That's wonderful, {name}! Now what grade are you in? ")

if grade in ["9", "9th", "Grade 9", "9th grade"]:
    print("Really? I'm also in 9th grade!")
else:
    print(f"Wonderful! So how's {grade} like?")

extracurricular = input("So, what extracurricular are you planning to take at Hendrickson? We offer athletics, band, theater and debate! ")

if extracurricular.lower() == "athletics":
    sport = input("Cool! What sport are you planning on playing? ")
elif extracurricular.lower() == "band":
    instrument = input("Cool! So what instrument do you play? ")
    print(f"You play the {instrument}? Neat!")
elif extracurricular.lower() == "debate":
    print("Awesome! I'm also in debate. Hope I'll see you in practice or in class!")
elif extracurricular.lower() == "theater":
    print("Oh! You should go talk with my friend who's in theater. She can give you some pointers on how that class works.")