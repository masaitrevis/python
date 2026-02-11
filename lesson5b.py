# functions with parameters

def greet(name):
     print("Hi" ,name, "Welcome to MODCOM")
greet("Trevis")


def add(num1,num2):
     sum=num1+num2
     print("The sum is" ,sum)

add(num1=30,num2=50)
add(num1=30,num2=70)
add(num1=70,num2=50)

def subtract(num1,num2):
     
     subtract=num1-num2
     print("The difference is" ,subtract)
subtract(num1=80,num2=20)

def product(num1,num2):
     product=num1*num2
     print("The product is" ,product)
product(num1=80,num2=20)

def division(num1,num2):
     division=num1/num2
     print("The division is" ,division)
division(num1=80,num2=20)

def modulus(num1,num2):
     modulus=num1%num2
     print("The modulus is" ,modulus)
modulus(num1=80,num2=20)

def floordivision(num1,num2):
    
     floordivision=num1//num2
     print("The floor division is" ,floordivision)
floordivision(num1=80,num2=20)

def simpleinterest(principal,rate,time):
     
     simpleinterest=principal*rate/100*time
     print("The simple interest is" ,simpleinterest)
simpleinterest(principal=8000,rate=10,time=2)

def areacircle(radius):
     
     areacircle=22/7*radius*radius
     print("The area of circle is" ,areacircle)
areacircle(radius=7)


def areatriangle(base,height):
   
    areatriangle=1/2*base*height
    print("The area of triangle is" ,areatriangle)
areatriangle(base=8,height=10)

def areasquare(side):
     
     areasquare=side*side
     print("The area of square is" ,areasquare)
areasquare(side=80)


def bodymassindex(weight,height):
     bodymassindex=weight/height**2
     print("The body mass index is" ,bodymassindex)
bodymassindex(weight=90,height=1.5)
     

