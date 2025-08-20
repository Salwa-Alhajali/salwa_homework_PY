with open ("file.txt","w") as f:
    x="name:"+input ("enter your name \n") +"\ndetils:"+input ("enter details as you like\n")
    f.write(x)
    
with open("file.txt","r") as f:
    print(f.read())
