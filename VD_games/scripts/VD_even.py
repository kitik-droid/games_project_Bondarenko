from prompt import string
import random

def is_even(number):
	return number % 2 == 0

def run_even_game():

    print("Welcome to the Brain Games!")
    name = string("May I have your name? ")
    print(f"Hello, {name}!")
    print('Answer "yes" if the number is even, otherwise answer "no".')
 
    correct_answers = 0

    while correct_answers < 3:
        number = random.randint(1, 100)
        print(f"Even or not?:{number}")
        user_answer = input()
        print(f"Your answer:{user_answer}")

        if is_even(number):
            correct_answer = "yes"
        else:
            correct_answer = "no"

        if user_answer == correct_answer:
            print("You're good")
            correct_answers += 1
        
        else:
            print("Oops, incorrect")
            print(f"Ok,{name}, let's start again")
            return
    
    print(f"My congrats,good work, {name}!")

