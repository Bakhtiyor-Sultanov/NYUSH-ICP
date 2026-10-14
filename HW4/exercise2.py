hand=input("Enter your hand: >")
cards={
    "A":1,
    "K":10,
    "Q":10,
    "J":10,
    "2":2,
    "3":3,
    "4":4,
    "5":5,
    "6":6,
    "7":7,
    "8":8,
    "9":9,
    "1":10,
    "0":0
}
sum_cd=[]
for i in hand:
    sum_cd.append(cards[f"{i}"])
if "A" in hand and sum(sum_cd)+10<21:
    sum_cd.append(10)

print(sum_cd)

if sum(sum_cd)<17:
    print("Hit")
if sum(sum_cd)>=17 and sum(sum_cd)<=21:
    print("Stay")
if sum(sum_cd)>21:
    print("Bust")
    
    
