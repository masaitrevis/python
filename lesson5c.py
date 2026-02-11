def even():
     for number in range(20,51):
          if number%2==0:
               print(number)
even()


def test():
     number=30
     if number%3==0 and number%5==0:
          print("FizzBuzz")
     elif number%5==0:
          print("Buzz")
     elif number%3==0:
          print("Fizz")
     else:
          print("not divisible")
test()