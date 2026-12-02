# fizzbuzz.py
# Prints numbers from 1 to 100.
# For multiples of three print "Fizz" instead of the number.
# For multiples of five print "Buzz".
# For multiples of both three and five print "FizzBuzz".

for i in range(1, 101):
    output = ""
    if i % 3 == 0:
        output += "Fizz"
    if i % 5 == 0:
        output += "Buzz"
    print(output or i)
