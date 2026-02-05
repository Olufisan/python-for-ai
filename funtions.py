
def greet():
    print("hello world")
    print("Good morning people")

greet()


def temperature_check():
    temparature = 25
    if temparature >= 45:
        print("it is hot!!!")
    else:
        print("it is a very nice day¬!!!")
                
temperature_check() 



def greet(first_name, last_name):
    print (f"Hello, {first_name} {last_name}")

greet(first_name="Olufisan", last_name="Ogunbanjo")

def calculate_total(price, tax_rate, discount):
    tax= price * tax_rate
    final_price = price + tax - discount
    print(f"Total: ${final_price}")

calculate_total(price=100, tax_rate=0.08, discount=10)
   
