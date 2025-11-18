from cryptography.fernet import Fernet

'''
def write_key():
    key=Fernet.generate_key()
    with open('key.key','wb') as key_file:
        key_file.write(key)

write_key()
'''

def load_key():
    file=open('key.key','rb')
    key=file.read()
    file.close()
    return key

# M_pwd=input('what is master password?')

key=load_key() 

fer=Fernet(key)






def view():
    with open('pass.txt','r') as f:
        for line in f.readlines():
            data=line.strip()
            user,passw=data.split('|')
            print(f'user:{user} \t password:{ fer.decrypt(passw.encode()).decode() }')

def add():
    accname=input('account name')
    pwd=input('password stored')

    with open('pass.txt','a')as f:
        f.write(accname + "|" + str(fer.encrypt(pwd.encode()).decode()) + "\n")



while True:
    mode=input('would you like to add new password to existing ones?(view,add)press q t quit: ').lower()
    if(mode=='q'):
        break
    elif (mode=='view'):
        view()
    elif (mode=='add'):
        add()
    else:
        print('invalid mode')