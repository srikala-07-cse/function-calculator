def add(a,b):
  return a+b
def sub(a,b):
  return a-b
def mul(a,b):
  return a*b
def div(a,b):
    if b==0:
      return "we cannot divide with zero"
    return a/b
  print("---function calculator---")
  print("1.add")
  print("2.subtract")
  print("3.multiply")
  print("4.divide")
choice=input("choose(1-4):")
n1=float(input("first number:"))
n2=float(input("second number:"))
if choice=="1":
  print("result:",add(n1,n2))
elif choice=="2":
  print("result:",sub(n1,n2))
elif choice=="3":
  print("result:",mul(n1,n2))
elif choice=="4":
  print("result:",div(n1,n2))
else:
  print("wrong choice!")
