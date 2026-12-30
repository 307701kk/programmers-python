def solution(phone_number):
    answer = ''
    num = len(phone_number) - len(phone_number[:-4])
    
    return '*'*(len(phone_number)-num)+phone_number[-4:]