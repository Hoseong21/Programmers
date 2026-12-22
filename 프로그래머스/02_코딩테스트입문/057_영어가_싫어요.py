def solution(numbers):
    dict_num = {0: 'zero', 1: 'one', 2: 'two', 3: 'three', 4: 'four', 5: 'five', 6: 'six', 7: 'seven', 8: 'eight', 9: 'nine'}
    
    for key, value in dict_num.items():
        numbers = numbers.replace(value, str(key))  
    return int(numbers)