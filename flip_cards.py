import random


def flip_cards(words):
    points = 0
    total_words = len(words)
    while True:
        if not words:
            print("You named all of the words, good job!")
            print(
                f"You named all of the words, your score is: {points}/{total_words}")
            break
        word_keys = list(words.keys())
        random.shuffle(word_keys)
        for word in word_keys:
            guess = input(f"How do you say '{words[word]}' in French? ")
            if guess.lower() == word.lower():
                print("Congratulations, next!")
                del words[word]
                points += 1
                break
            else:
                print("Incorrect. Try again!")


flip_cards({
    "Bonjour": "Hello",
    "Merci": "Thank you",
    "Bonsoir": "Good evening"
})
