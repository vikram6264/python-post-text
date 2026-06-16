try:
   
      marks = int(input("enter the marks"))
      if marks<0 or marks > 100:
        raise Exception 
    
      else:
        print("good marks")

except Exception as a:
   print("invalidmarks")        


try:
      age = int(input("enter the age"))
      if age <15 or age>30:
        raise Exception

      else:
        print("valid age")

except Exception as e:
    print("invalidageError")



else:
   print("student successfully registered")    
    

