def is_armstrong_number(number):
    digits = str(number)
    power = len(digits)
    total = 0
    for x in digits:
        total = total + int(x)**power
    return total == number
    
        
