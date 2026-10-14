num=int(input("How many words will you enter? >"))

while num <3 or num >6:
    print("Invalid input. Please enter a number between 3 and 6")
    num=int(input("How many words will you enter? >"))
if num >=3 and num <=6:
    list={}
    lengths=[]
    for i in range(num):
        a=input(f"Word #{i} please: ")
        list[f"{len(a)}"]=a
        lengths.append(len(a))    
    print(lengths)
    print(f'Shortest: {list[f"{min(lengths)}"]}')
    print(f"Longest: {list[f'{max(lengths)}']}")
    print(f"Average Length:{sum(lengths)/len(lengths)}")
