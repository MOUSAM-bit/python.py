CONDITIONAL BRANCHING

IF 
IF-ELSE
NESTED IF ELSE

1.choose between a block of code if it is true


 >>> age = 18
>>> if age>=18:
...     print("you can register")
output
you can register


2. if- else condition

>>> num = 5
...
... if num % 2 == 0:
...     print("Even")
... else:
...     print("Odd")
...
Odd

if we input any number in that case 
 num = int(input("Enter a number: "))
...
... if num % 2 == 0:
...     print("Even Number")
... else:
...     print("Odd Number")
...
Enter a number: 

a.example

>>> num = int(input("Enter a number: "))
...
... if num % 2 == 0:
...     print("Even Number")
... else:
...     print("Odd Number")
...
Enter a number: 64
Even Number
>>>

b.example

 num = int(input("Enter a number: "))
...
... if num % 2 == 0:
...     print("Even Number")
... else:
...     print("Odd Number")
...
Enter a number: 73
Odd Number



IF ELSE IF CONDITION


>>> marks = 75
...
... if marks >= 90:
...     print("Grade A")
... elif marks >= 70:
...     print("Grade B")
... else:
...     print("Grade C")

ID WE NEEND TO INPUT ANY KIND OF NUMBER OR VALUE
EXAMPLES
>>> marks = int(input("Enter your marks: "))
...
... if marks >= 90:
...     print("Grade A")
... elif marks >= 70:
...     print("Grade B")
... else:
...     print("Grade C")
...
Enter your marks: 98
Grade A>>> marks = int(input("Enter your marks: "))
...
... if marks >= 90:
...     print("Grade A")
... elif marks >= 70:
...     print("Grade B")
... else:
...     print("Grade C")
...
Enter your marks: 39
Grade C




LOOP IN PYTHON

1. FOR LOOP
Used when the number of iteration is known
>>> for i in range(5):
...     print(i)
...

OUTPUT
0
1
2
3
4


2.WHILE LOOP
Used when the number of iterations is not known beforehand.
Python
>>> i = 1
...
... while i <= 5:
...     print(i)
...     i += 1
...
OUTPUT
1
2
3
4
5

3.
LOOP CONTROL STATEMENT
break
Stops the loop immediately
 for i in range(1, 6):
...     if i == 3:
...         break
...     print(i)
...

OUTPUT
1
2


4.
LOOP CONTROL STATEMENT
CONTINUE 


>>> for i in range(1, 6):
...     if i == 3:
...         continue
...     print(i)
...

OUTPUT
1
2
4
5

5. PASS
for i in range(5):
    pass