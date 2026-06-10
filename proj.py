print("Hi, How are you feeling today (good/bad)")

mood = input().lower()

if mood == "good":
    print("Im glad to hear that.")

elif mood == "bad":
    print("Im sorry for how you feel. i hope you feel better soon")

print("Whats your favorite genre of movies (adventerous/ horror/romcoms/drama). I would like to suggest some")

genre = input().upper()

if genre == "horror":
    print("Wow thats a great choice, you can watch conjouring, insidious and obsession if you like those types of movies")

elif genre == "romcom":

    print("Wow thats a great choice, you can watch 10 things i hate about you, Flipped and how to lose a guy in 10 days if you like those types of movies")

elif genre == "drama":
    print("Wow thats a great choice, you can watch the amazing spiderman, scream and titanic if you like those types of movies")

elif genre == "adventerous":
    print("Wow thats a great choice, you can watch the marvel movies, jurassic park and red blood sky if you like those types of movies")

else:
    print("Thats a great choice!. You can go search letterboxd for movies of those genres")

print("It was nice having someone to chat with. Goodbye!")