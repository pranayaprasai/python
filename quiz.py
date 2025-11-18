YES=('YES','Y')
NO=('NO','N')

def ques():
    score=0
    while True:
        answer=input('What does CPU stand for?').lower()
        if answer=='central processing unit':
            print('correct!')
            score+=1
            break
        else:
            print('incorrect')


    answer=input('What does gPU stand for?').lower()
    if answer=='graph processing unit':
        print('correct!')
        score+=1

    else:
        print('incorrect')
    
    answer=input('What does RAM stand for?')
    if answer=='random acess memory':
        print('correct!')
        score+=1
    else:
        print('incorrect')
    print(f'Your score:{score}')


print('Welcome my quiz')
while True:
    a=input("Type Y to play and N to not play: ")
    a1=a.upper()
    if(a1 in YES):
        print('play')
        ques()
        
    elif(a1 in NO):
        print('dont play')
        break
    else:
        print('invalid input')
