#პირველი პროგრამა
a=int(input("შეიყვანე პირველი კათეტის სიგრძე: "))
b=int(input("შეიყვანე მეორე კათეტის სიგრძე: "))

hipoten=(a**2+b**2)**(1/2)
print("ჰიპოტენუზის სიგრძე არის:", hipoten)

area=(a*b)/2
print("მართკუთხა სამკუთხედის ფართობი არის:", area)

print()



# მეორე პროგრამის დასაწყისი
seconds=int(input("შეიყვანე წამების რაოდენობა: "))
print("აი დაგითვალე რამდენი საათი, წუთი და წამია ის.")

hours=seconds//3600
other=seconds%3600
minuts=other//60
seconds=other%60

print(hours,"საათი,", minuts,"წუთი და", seconds,"წამი.")