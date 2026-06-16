set ={"vikram","amit","amit","ajay","abhi","ajay"}

print(set)

set.add("sohit")
set.add("om")

print(set)

# dictionary
dict ={
    "vikram":58,
    "amit":88,
    "ajay":60,
    "om":33
    }

for name,marks  in dict.items():
    if marks >= 75:
        print("distinction")

    elif marks >= 60:
        print("pass")

    else:
        print("fail")        
