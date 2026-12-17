def chekc_age(age):
    if age < 14:
        return "Бала"
    elif age < 18:
        return "Подросток"
    else:
        return "Взрослый"


    def count_pair(num):
        count = 0
        for n in num:
            if n % 2 == 0:
                count += 1
                return count

print(count_pair([1, 2, 3, 4, 5, 6]))



import json

def best_player():
    try:
        with open("players.json", 'r', encoding='utf-8') as f:
    except(FileNotFoundErrror, json.JSONDecodeError):
        return None
    if not players:
        return None

    return max(players, key=players.get)