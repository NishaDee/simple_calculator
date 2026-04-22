'''
utility function for the calculator package
'''
def is_valid_number(value):
    try:
        float(value)
        return True
    except ValueError:
        return False
    
def is_even(number):
    '''check if input is even'''
    return number % 2 == 0