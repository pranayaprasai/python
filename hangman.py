import random;
word_list=["advark","baboob","camel"]
word=random.choice(word_list)
wordLength=len(word)
endofgame=False
display=[]
lives=6


print(f"your word{word}")
for letter in range(wordLength):
    display+="_"


while(not endofgame):

    guess=input("guess a char").lower()
    # for letter in word:
    

    for position in range(wordLength):
        letter=word[position]
        if letter==guess:
            display[position]=letter

    print(display)
    
    if guess not in word:
        lives-=1
        if lives==0:
            endofgame=True
            print("lost")


    if "_" not in display:
        endofgame=True
        print("you win") 