import random
INPUT={1,2,3,4,5,6,7,8}



   
def win():
    j=random.randint(1,8)
    print(j)
    while True:
        a=int(input('enter number 1-8: '))
        if a  in INPUT:
            if a==j:
                print('correct ans')
                win()
            elif a>j:
                print('num is low')
            else:
                print('num is high')


        else:
            print('dont play')
            break


win()





