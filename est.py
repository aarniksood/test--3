dicti = {"S1": 1, "S2": 2 , "S3": 3, "S4":4, "S5": 5}
sum = dicti.get("S1")+ dicti.get("S2") + dicti.get("S3") + dicti.get("S4") + dicti.get("S5")
avg = sum/5
print("average marks is:", avg)
top = dicti.get("S5")
low = dicti.get("S1")
print("highest score :", top, "marks")
print("lowest score:", low, "marks")
print("Enter a student serial number to view his/her marks")
print("1 - 5")
print("thankyouhomwe")