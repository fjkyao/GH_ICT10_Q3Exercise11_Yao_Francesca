# if and if-else statement in Python
from pyscript import display, document


'''def positive_or_negative(e):
    document.geElementById('output').innerHTML = ' '
    num1 = int(document.getElementById('input1').value) # this one will get the value and convert into an integer

    if num > 0: # if statement
        display(f'Number {num1} is a positive number', target='output')
    else: # else statement
        display(f'Number {num1} is a negative number', target='output')'''


'''def odd_or_even(e):
    document.geElementById('output').innerHTML = ' '
    num1 = int(document.getElementById('input1').value)
            
    if num1 % 2 == 0: # will check if the input has a remainder
        display(f'Number {num1} is an even number', target='output')
    else: # else statement
        display(f'Number {num1} is an odd number', target='output')'''

    
def weather_update(e):
    document.getElementById('output').innerHTML = ' '
    weather = document.getElementById('input1').value.lower()

    if weather == 'raining':
        display(f'Bring an umbrellla', target='output')
    else:
        display(f'Wear your sunglasses', target='output')