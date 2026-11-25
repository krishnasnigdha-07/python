a=1j
'''print(type(a))
print(a)'''
#(''') is a way of commenting multiple lines in python
a= "Happy Father's Day"
b=a[1:6]
print(b)

#list[]
a=[10, 2.3, False, "Hello", 1j, ['lmnop', 'b']]
print(a[3][-1])

#tuple()
a=(10, 2.3, False, "Hello", 1j, ('lmnop', 'b'))
print(a[-1])

#set{} is unordered and unindexed
a={10, 2.3, False, "Hello", 1j, 2.3, ('lmnop', 'b')}
print(a)

#dictionary{} is unordered, changeable and indexed {key:value}
a={1: "Hello", 2: "World", 3: "Python"}
print(a[2])
b={'a':'hello','b':'world', 'c': 'python'}
print(b['b'][1])

#Slicing is used to get a part of the string, etc. We use (:) operator. variable[start:stop:step]
a='Hello'
print(a[0:-1])
print(a[0:4+1]) #here 4+1 is used to include the last index
print(a[2:4-1])
a='Good Morning'
print(a[7:10+1])
print(a[-1:-12-1:-1]) #reversing
print(a[::-1]) #reversing
print(a[1:5+1:2])
print(a[5:11+1:3])
print("\n\n")
'''a=int(input("Enter a number: "))
b=a
print("Multiplied by 3: ", b*3)

a=eval(input("enter:"))
print(a,type(a))'''
'''a=int(input('enter'))

if a%2==0:
    print("even")
else:
    print("odd")'''
'''l=eval(input("enter list:"))
if len(l)==5:
    print('yes')
else:
    print('no')'''
'''ch=input("Enter:")

if "A"<=ch<="Z":
    print('uppercase')
elif "a"<=ch<="z":
    print('lowercase')
else:
    print('not an alphabet')'''
'''un=input("Enter username:")
if un=='hero':
    print("correct username")
    pw=input("Enter password:")
    if pw=='hi@143':
        print('succesful login')
    else:
        print('incorrect pw')
else:
    print("incorrect username")'''
'''i=1
while i<=100:
    print(i)
    i+=1'''
'''i=2
while(i<=50):
    if i%2==0:
        print(i)
    else:
        i+=2'''
'''n= int(input("Enter a number:"))
rev=0
while(n>0):
    ld=n%10
    n=n//10
    rev=rev*10+ld
print(rev)'''

'''for i in range(1,100):
    print(i)'''
'''for i in range(1,51):
    if i%2==0:
        print(i,'even')'''
'''l=[10,20,30]
for i in l:
    print(i)'''
'''print(a[-4:-7:-1])'''
#with arg without return
'''def convert(s,out):
    for i in s:
        if 'a'<=i<='z':
            out+=chr(ord(i)-32)
        else:
            out+=i 
    return out
print(convert(input("Enter a string:"),''))'''
#WITHOUT ARGUMENT WITHOUT RETURN
'''def convert():
  s=input('enter:')
  out=''
  for i in s:
    if"a"<=i<="z":
      out+=chr(ord(i)-32)
    else:
      out+=i
  print(out)
convert()'''



#WITHOUT ARGUMENT WITH RETURN
'''def convert():
  s=input('enter:')
  out=''
  for i in s:
    if"a"<=i<="z":
      out+=chr(ord(i)-32)
    else:
      out+=i
  return out
print(convert())'''


#CREATING CLASS
'''class college:
  cname="GPLN"
  cloc='Hoodi'
s1=college()
s1.sname='Harish'
s1.phon=7019004305

s2=college()
s2.sname='Ram'
s2.sphon=9880442309

print(s1.cloc)
s1.cloc='KR Puram'
print('after changing')
print(s1.cloc)

print(s2.cloc)

print(college.cloc)'''

'''class college:
    cname="GPLN"
    cloc='HOODI'
    s1=college()
    print(s1.cname,s1.cloc)
    college,cloc='KR PURAM'
    print('changing loc wrt obj')
    s1.cloc='HOODI'
    print(s1.cloc)
    print(college,cloc)'''
class college:
    def __init__(self,name,phno,usn):
        self.name=name
        self.phno=phno
        self.usn=usn
    def display(self):
        print(self.name,self.phno,self.usn)
s1=college('krishna', 1234567890, '1GP20CS001')
s2=college('jemimah', 9876543210, '1GP20CS002')
s1.display()
s2.display()