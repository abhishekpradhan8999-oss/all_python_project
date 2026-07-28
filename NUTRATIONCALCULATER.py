print("-- WELCOME TO NUTRITON CALCULATOR--")
body_weight=float(input("please enter your body weight in KG:"))
kcal=body_weight*24
print("your daily KCAL requirement is: ",kcal)
protein=body_weight*1.5
print("your daily protein requirement is :",protein)
fats=body_weight*0.7
print("your daily fats requirement is :",fats)
fiber=kcal/1000*14
print("your daily fiber requirement is:",fiber)
carbohydrates=(kcal-(protein*4+59.5*9))/4
print("your daily carbohydrates requirementis :",carbohydrates)