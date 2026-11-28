#num1=float(input("enter first number:"))
#num2=float(input("enter second number:"))
#num3=float(input("enter third number:"))
#sum= ((num1+num2+num3))
#product=(num1*num2*num3)

#print(f"the sum is {sum:.3f}")
#print (f"the product is {product:,.0f}")


#weight= float(input("enter your weight in kilograms:"))
#height= float(input("enter your height in meters:"))
#bmi= (weight/height**2)
#print(f"your bmi is:{bmi:.1f}")
# 


class Greet:
    def __init__(self, full_name):
        self.full_name = full_name

    def say_hello(self):
        space_index = self.full_name.find(" ")
        first_name = self.full_name[:space_index]
        last_name = self.full_name[space_index + 1 :]
        first_name = first_name.capitalize()
        last_name = last_name.capitalize()
        print("Hi", first_name, last_name)


user_input = input("Enter your first and last name: ")
greeter = Greet(user_input)
greeter.say_hello()
print("first_name".split(" "))