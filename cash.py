#s=type of method to give tender (1=most change, 2=least change)
#c=price of item in cents
#p=amount paid in cents

def ff(s,c,p):

    return f(s,p-c)

def f(s,c):
    if (s==1):
        tender1=[0,0,0,0,0,c]
        return tender1
    elif (s==2):
        tender2=[0,0,0,0,0,0]
        for index, i in enumerate([100,50,25,10,5,1]):
            if (i>c): 
                pass
            else:
                tender2[index]=int(c/i)
                c=c-(i*tender2[index])
        return tender2
    else:
        return []

print(ff(2,1063,1100))