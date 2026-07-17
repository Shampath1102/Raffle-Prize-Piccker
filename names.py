def get_names():
    names = []
    count = 0 
    print("Enter Names")
    while True:
        name = input()
        if name!=' ':
            count+=1
            names.append(name)
        elif count<3:
            print("Enter atleast 3 names")
            continue
        else:
            break
    return names

if __name__=='__main__':
    print(get_names())