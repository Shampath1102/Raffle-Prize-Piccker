def get_prizes():
    prizes = [] 
    print("Enter Prizes in order")
    for i in range(3):
        prize = input()
        prizes.append(prize)
    return prizes


if __name__ == '__main__':
    print(get_prizes())