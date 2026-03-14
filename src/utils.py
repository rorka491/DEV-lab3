from random import randint 

operations = ('/', '*', '+', '-')

def get_random_operation():
    return operations[randint(0,3)]