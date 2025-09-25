'''d={'raju':{'eng':0,'phy':90,'math':46},
   'pinky':{'phy':45,'eng':65,'math':0},
   'sita':{'math':46,'eng':50,'phy':45},
   'mahesh':{'eng':0,'phy':19,'math':99}}

1.find the name(s) of the student with the highest total marks lowest total marks
output:highest marks:mahesh with 118
        lowest marks:pinky with 110
total_marks={}
for name in d:
    marks=d[name]
    total=sum(marks.values())
    total_marks[name]=total
highest_student=max(total_marks,key=total_marks.get)
highest_marks=total_marks[highest_student]

lowest_student=min(total_marks,key=total_marks.get)
lowest_marks=total_marks[lowest_student]

print(highest_student,highest_marks)
print(lowest_student,lowest_marks)'''
    
    
 
'''2.find the name(s) of the student who got 0 in english.
output:raju,mahesh'
 



3.difference between total marks of raju and sita.
output:raju total:136
        sita total:141
        difference:5
total_marks={}
for name in d:
    marks=d[name]
    total=sum(marks.values())
    total_marks[name]=total
total_maks=total_marks,key=total_marks.get
highest_marks=total_marks[total_maks]
print(total_maks,total_marks)

        
        
4.sort the dictionary in assending order by
i.values
ii.keys
input: d={'b': 3, 'a': 2, 'c': 1}  

Output: By_Values ={'c': 1, 'a': 2, 'b': 3}
	 By_keys = {'a': 2, 'b': 3, 'c': 1}

5.Fins the Students Names and Subjects who are get Zero in any subject

	Output= { ‘RAJU’:’ENG’, ‘PINKY’:’MATH’,’MAHESH’:’ENG’} 








6. Find the Ranks of the Students according to their Marks 
	Output={1:’SITA’,2:’RAJU’,3:’MAHESH’,4:’PINKY’ }

7.Write a Python program to count how many times each word appears in a sentence.
Enter a sentence: “ hello world hello python python python”
Output:{'hello': 2, 'world': 1, 'python': 3}


8. Find how many “n” present in the given range numbers 
	Start=100
	End=130
N=2
Output= 13 
N=2 , SO 2 IS OCCURRED 13 TIMES BETWEEN 100 TO 130
EX: 
102 → 1
112 → 1
120 → 1
121 → 1
122 → 2
123 → 1
124 → 1
125 → 1
126 → 1
127 → 1
128 → 1
129 → 1   total -13   IF N=3 THEN THE OUTPUT =4

9. Merge two dictionaries by adding the values of common keys.
d1 = {'a': 1, 'b': 2}
d2 = {'b': 3, 'c': 4}
Output={'a': 1, 'b': 5, 'c': 4}
d1 = {'a': 1, 'b': 2}
d2 = {'b': 3, 'c': 4}

output={}
for k in set(d1) | set(d2):
    
    output[k]=d1.get(k,0)+d2.get(k,0)
print(output)


10. Group a list of words into anagrams using a dictionary.
	Input=["bat", "tab", "cat", "act", "tac"]
	Output={'abt': ['bat', 'tab'], 'act': ['cat', 'act', 'tac']}

11. Given a dictionary where values can repeat, return a reverse dictionary where each value maps to a list of keys.
	Input={'a': 1, 'b': 2, 'c': 1}
	Output={1: ['a', 'c'], 2: ['b']}


12. Convert a dictionary to a list of tuples and sort by keys in descending order.
	Input={'x': 5, 'a': 10, 'm': 3}
	Output=[('x', 5), ('m', 3), ('a', 10)]


13. Return a dictionary with the count of vowels and consonants in a string.
	Input: "hello world"
Output: {'vowels': 3, 'consonants': 7}

s="hello world"
output={}
for i in range(0,len(s):
    if 
    



14. Map each character in a string to a list of its positions (indices).
	Input: "banana"
	Output: {'b': [0], 'a': [1, 3, 5], 'n': [2, 4]}


15. Map each word to a set of its unique characters.
	Input: ["hello", "world"]
	Output: { 'hello': {'h', 'e', 'l', 'o'}, 'world': {'w', 'o', 'r', 'l', 'd'} }'''
'''st=["hello","world"]
output={}
for i in st:
    output[i]=set(i)
print(output)'''

'''21. find largest sequence 
input = [1,2,3,4,1,2,4,5,6] 
output = [1,2,3,4]

x=[1,2,3,4,1,2,4,5,6]
output=[]
for i in range(0,len(x)):
    
current=[]
if i not in cuurent:
    if 

22.Find all permutation
input = 'abc' 
output = ['abc','abc','bac','bca','cab','cba']
import random
s='abc'
x=list(s)
output=[]
while True:
    random.shuffle(x)
    st=''.join(x)
    if st not in output:
        output.append(st)
    if len(output)==6:
        break
print(output)


23. find common values in three set
a = [1,2,3,4]
b = [3,5,6,7]
c= [3,7,8,9]
expect output = [3]


a = [1,2,3,4]
b = [3,5,6,7]
c= [3,7,8,9]
output=list(set(a)&set(b)&set(c))
print(output)


24. Print the following pattern 
			       A         
                             A B A       
   			   A B C B A     
 		         A B C D C B A   
                       A B C D E D C B A 
  		         A B C D C B A   
   		           A B C B A     
     			     A B A       
      			       A    
25.Reverse the list without slicing and built in methods
	L=[5,4,3,2,1]
	Output=[1,2,3,4,5]
l=[5,4,3,2,1]
output=[]
for i in l:
    output=[i]+output
print(output)'''

'''1.map the characters in a string to a list of its positions(indexs)
input='banana'
output={'b':[0],'a':[1,3,5],'n':[2,4]

st='banana'
output={}
for i in range(len(st)):
    char=st[i]
    if char in output:
        output[char].append(i)
    else:
        output[char]=[i]
print(output)'''

'''2.given a dictionary where values can repeat,return a reverse dictionary,where
each value map to a list of keys
output={1:['a','c'],2:['b']}
 
x = {'a': 1, 'b': 2, 'c': 1}
output={}
 
for key, value in x.items():
    if value in output:
        output[value].append(key)
    else:
        output[value]=[key]
print(output)



    
3.group all the anagrams
input=['bat','tab','cat','act','tac']
output={'abt':['bat','tab'],'act':['cat','act','tac']}
x=['bat','tab','cat','act','tac']
for j in range(0,len(x)):
    for i in range(0,len(x)-j-1):
        if x[i]>x[i+1]:
            x[i],x[i+1]=x[i+1],x[i]
print(x)

output={}
for i in x:
    s=''.join(sorted(i))
    if s in output:
        output[s].append(i)
    else:
        output[s]=[i]
print(output)
4.arrange the details in assending order        
students=[{"name":"john","grade":"d"},{"name":"jane","grade":"c"},
          {"name":"jim","grade":"a"}]       
#x=(students[::-1])
output=[]
for i in students:
    output=[i]+output
print(output)

#june4th
#1.count the number of lines, number of words & number of characters, expert spaces.

st="we are good students"
words=st.split()
output=[]
cnt=0
for word in words:
    if word not in output:
        cnt=words.count(word)
        print(word,'-',cnt)
        output.append(word)
        lines=st.split('\n')
print('lines',len(lines))
for word in words:
    if word !='' and word !='\n':
        cnt=cnt+1
st=1
print('word counts',cnt)

#5.palindroms from the given list (with out using any bult in methods
x=['madam','vcube','sos','python','malayalam']
output=[]
for i in x:
    if i==i[::-1]:
        output.append(i)
print(output)

output=[]

for i in x:
    char=''
    for j in range(len(i)-1,-1,-1):
        char=char+i[j]
    if i==char:
        output.append(i)
print(output)

#3.longest substring
st='abcdcsdijs'
output=''
for i in st:'''

#june5
#1.find the longest common prefix among an array of strings.
#output:"f1"
#x = ["flower", "flow", "flight"]
 
'''output=""
short=len(x[0])
for i in x:
    if len(i)<short:
        short=len(i)
for i in range(short):
    for j in range(len(x)-1):
        if x[j][i]!=x[i+1][1]:
            break
    else:
        output=output+x[j][i]
print(output)

def longest_common_prefix(strs):
    if not strs:
        return ""      
    strs.sort()        
    first = strs[0]
    last = strs[-1]
    i = 0   
    while i < len(first) and i < len(last) and first[i] == last[i]:
        i += 1       
    return first[:i] 
x = ["flower", "flow", "flight"]
output = longest_common_prefix(x)
print(output)  '''
                   
                
    
#2.find the first repeated word in a sentenc
'''st="He had had quite enough of this nonsense"
output=""
cnt=0
x=st.split()
for i in x:
    cnt=cnt+1
    if cnt==2:
        output=output+(i)
print(output)'''

'''x='abbc'
output={}
for i in x:
    if i not in output:
        output[i]+=1
    else:
        output[i]=1
print(output)'''

#1.create a function that split a list into chunks of size n. output=[[1,2,3,4],[5,6,7,8],[9]],n=4

'''def funchk(x,n):
    output=[]
    for i in range(0,len(x),n):
        output.append(x[i:i+n])
    return output
x=[1,2,3,4,5,6,7,8,9]
n=4
res=funchk(x,n)
print(res)'''

'''#2.create a function that accepts a list and return a sorted list(element position will be same)
x=[30,70,50,30,10,20,90,60]
#output=[20,'jy',30,30,'py',50,90,'qy']

for j in range(0,len(x)):
    for i in range(0,len(x)-j-1):
        if x[i]>x[i+1]:
            x[i],x[i+1]=x[i+1],x[i]
print(x)

def sorted(x):
    for i in range(len(x)):
        for j in range(i+1,len(x)):
            if type(x[i])==type(x[j]):
                if x[i]>x[j]:
                    x[i],x[j]=x[i],x[j]
    return x               
z=[30,'py',50,30,'jy',20,90,'qy']
result=sorted(z)
print(result)'''


#june10th
#1.print the following pattern by using recursive function
#intput=5 output=54321012345
'''def pattern(n):
    print(n,end='')
    if n==0:
        return
    pattern(n-1)
    print(n,end='')
pattern(5)'''
    
#2.check the give  number id prime or not(with out loops)
'''def prime(n,d=2):
    if n%d==0:
        return False
    elif d<=n//2:
        return prime(n,d+1)
    else:
        return True
res=prime(4)
print(res)'''
#3.sum the give number until it become single digit(recursive function)
#intput=5643 >ArithmeticError 5+6+4+3=18>ArithmeticError 1+8=9 output=9
'''def sumofdigit(n):
     if n<=9:
         return n
     else:
         return sumofdigit((n%10)+sumofdigit(n//10))
n=int(input("enter a number:"))
print(sumofdigit(n))'''
#4.print n number of odd numbers(with out loops)use recursive function
# n=5 output=1,3,5,7,9
'''def oddnumbers(n):
    if n==0:
        return
    elif n%2==1:
        return oddnumbers(n+1)
res=oddnumbers(5)
print(res)'''
#5.count the zeros in the given number using recursive function
#input=1020300 output=4

#1.input='hello',output={'h': 1, 'e': 1, 'l': 2, 'o': 1}
'''
def outerfun(fun):
    d ={}
    def innerfun(num):
        for i in num:
            if i not in d:
                d[i]=1
            else:
                d[i]+=1
        return d
        
    return innerfun

@outerfun

def _isstr(x):
    return x

num="hello"
print(_isstr(num))
'''
#2.input='hello' output='hElLo'.
'''
def outerfun(fun):
    
    def innerfun(s):
        output =''
        for i in range(len(s)):
            if i%2 != 0:
                output+=s[i].upper()
            else:
                output=output+s[i]
        return output
    return innerfun
@outerfun

def original(s):
    return s
s = 'hello'
print(original(s))
'''
#3.input='apple apple ball',output={'apple':2,'ball':1}
'''def outerfun(fun):
    def innerfun(x):
        D ={}
        for i in x:
            if i not in D:
                D[i]=1
            else:
                D[i]+=1
        return D
    return innerfun
@outerfun


def original(x):
    res = s.split()
    return res
s ='apple apple ball'
print(original(s))
'''
#4.rotate  list to the right by k positions
#x=[1,2,3,4], k=2, output=[3,4,1,2]

#5.flatten a nested list and return the sorted result
#x=[[3,1],[2]], output=[1,2,3]
#6.splita list into chunks of a given size
#x=[1,2,3,4,5], size=2 output=[[1,2],[3,4],[5]]

'''li =[1,2,3,4,5,6,7]
print(li[1:-2])'''


#1.neon
'''num=int(input('enter a number'))
neon=0
s=num**2
while s>0:
    t=s%10
    neon+=t
    s=s//10
if neon==num:
    print(f'{num} is the neon')
else:
    print(f'{num} not neon')'''
#.1 to 10000 find neon numbers
'''def neon(num):
    neon=0
    s=num**2
    while s>0:
        t=s%10
        neon+=t
        s=s//10
     if neon==num:
         return True
    else:
        return False
for i in range(10000):
    if neon(i)==True:
        print(i)'''
#2.output:
#output:1+2+4+7=14
'''x = [1,2,3,4,5,6,7,8,9,10]
i = 0
step = 1
output= []
while i < len(x):
    output.append(x[i])
    i += step
    step += 1
print(output)
print(sum(output))

#3.
x=[[1,2]]*10
print(x[1][0]+x[2][1])'''

#1 write a pyhton program to find return all substrings of a string that are pallindromes
#input="madam"
#op=["m",'a','d',a','m','ada','madam']



#2 WAPP to group words by their starting letter
#input=['apple','banana','apricot','blueberry']
#output={'a':['apple','apricot'],'b':['banana','blueberry']}
'''x=['apple','banana','apricot','blueberry']
output={}
for i in x:
    if i[0] in output:
        output[i[0]]+=[i]
    else:
        output[i[0]]=[i]
print(output)'''

#3.write a python program to group a list of words into anagram
#input=["listen","silent","enlist","hello","ohlle"]
#output=[["listen","silent","enlist],["hello","ohlle"]]

#4.write a recursive function in python that takes a non-negative integer as input and returns its binary
#input=13
#output='1101'

#5.write a python program to find the longest word in a palindrome
#input="my mom and dad saw a racecar today"
#output="racecar"

'''rows=int(input('enter a  rows'))
for i in range(rows+1):
   print("*"*i)'''

'''rows=int(input("enter a rows:"))
for i in range(rows+1):
    print("*"*(rows-i))'''    


'''import requests
get_url='http://127.0.0.1:8000/api/getemployeesapi/'
data={
        "empno": "rr",
        "empname": "hari",
        "salary": 101000,
        "empaddres": "hhhh",
        "department": 1
    }
resp=requests.post(data)
print(resp.json())

for i in range(1,101):
    if i%2==0:
        print(i)


n=int(input('enter a number:'))
while n<=100:
    if n%2==0:

        print(n)'''
'''output: 10101
        01010
        10101
        01010
        10101
n=5
for i in range(1,n+1):
    for j in range(1,n+1):
        if (i+j)%2==0:
            print(1,end='')
        else:
            print(0,end='')
    print()'''

'''x=input('Enter a string:')
if x==x[::-1]:
    print('palindrom')
else:
    print('not palindrom')'''

'''s='hari'
output=''
for i in s:
    output=i+output
print(output)

x=['a','b','c']
y=[1,2,3]
for i,j in zip(x,y):
    print(i,j)'''

'''x={"name","age","addrs"}
y={"hari",23,"hyd"}
for i,j in zip(x,y):
    print(i,j)'''

'''x=[1,2,3,2,1,4,3]
output=[]
for i in x:
    if i not in output:
        output.append(i)
print(output)'''

'''x="apple"
output=[]
for i in range(len(x)):
    output=x[i].count()'''

'''class Student:
    def __init__(self,name,age,addres):
        self.name=name
        self.age=age
        self.addres=addres
    def info(self):
        print(f"name:{self.name},age:{self.age},addres:{self.addres}")
obj=Student("hari",23,"hyd")
obj.info()'''
    
'''try:
    num=int(input('enter a number:'))
    den=int(input('enter a number:'))
except ZerodivisionError():
    print('zeros or not div')
except ValueError():
    print('only intiger values')
finally:
    print('any were is excutions this block')

file open=read(D:\\python)

for num in range(2,101):
    for d in range(2,(num//2)+1):
        if num%d==0:
            break
    else:
        print(num)

def Numcheck(n):
    for d in range(2,(n//2)+1):
        if n%d==0:
            return False
    else:
        return True
n=int(input('Enter a number:'))
res=Numcheck(n)
print(res)


def Perfect(n):
    sum=0
    for d in range(1,(n//2)+1):
        if n%d==0:
            sum=sum+d
    if sum==n:
        return True
    else:
        return False
n=int(input('Enter a numner:'))
res=Perfect(n)
print(res)'''

'''def isprime(num):
    for d in range(2,(num//2)+1):
        if num%d==0:
            return False
    else:
        return True



x=[1,2,[3,4,[5],6],7]
def flatten(y):
    op=[]
    res=[]
    for i in y:
        if type(i)==list:
            op.extend(flatten(i))
        else: 
            op.append(i)
    for j in op:
        if isprime(j):
            res.append(j)
    return res

print(flatten(x))









x=[1,4,2,6,7,8,5]

m1=0
m2=8
for i in range(len(x)):
    if x[i]>int(m1):
        m1=x[i]
    if x[i]<m2:
        m2=x[i]

print(f'maxx number is {m1}')
print(f'min numnber is {m2}')



x=[1,2,3,4]
y=[1,2,5]
res=list(set(x)& set(y))
print(res)'''


'''x=[10,20,30,5]
max=0
min=30
for i in range(len(x)):
    if x[i]>max:
        max=x[i]
    elif x[i]<min:
        min=x[i]
print(f" max {max}")
print(f"min is {min}")'''
'''

first=0
second=0
for i in x:
    if i>second:
        second=i
print('second=',second)
'''
'''x=[2,5,9,23,76]
m1=float('-inf')
m2=float('-inf')
for i in x:
    if i>m1:
        m2=m1
        m1=i
print(m2)'''

'''x=["hari","phani","anu"]
y=[10,20,45]
for i,j in zip(x,y):
    print(i,j)'''

'''a=["hari","srinu","phani"]
b=[10,20,50]
dictonary=dict(zip(a,b))
print(dictonary)

dict={"name":"hari","age":21,"addres":"hyd"}
res=dict.values()
print(res)

x=[1,2,4,3,6,5]
for i in range(0,len(x)):
    for j in range(0,len(x)-i-1):
        if x[j]>x[j+1]:
            x[j],x[j+1]=x[j+1],x[j]
print(x)

def dec(fun):
    def wrapper():
        print("*")
        fun()
        print("$")
    return wrapper
@dec
def hai():
    print("hello")
hai()'''
#fibbonacci serios using recursive function
'''def fib(n):
    a=0
    b=1
    for _ in range(n):
        print(a,end=" ")
        a=b
        b=a+b
fib(7)'''
# chect is anagram or not 
'''def is_anagram(s1,s2):
    return sorted(s1) == sorted(s2)
print(is_anagram("listen","silent"))'''

#find the given string count vowels
'''s="programming"
v="aeiou"
cont=sum(1 for ch in s if ch.lower() in v)
print(cont)
for char in v:
    cnt=s.count(char)
print(cnt)'''


 
'''class Num:
    def __init__(self, num):
        self.num = num

    def isperfect(self):
        total = 0
        for d in range(1, (self.num // 2) + 1):
            if self.num % d == 0:
                total += d
        return total == self.num

 
number = int(input("Enter a number: "))
obj = Num(number)

if obj.isperfect():
    print("Is perfect")
else:
    print("Not perfect")''' 

            
    

        



              




    
 






    
    



    
