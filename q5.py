def check_divisibility(num, divisor):
 if not (isinstance(num, float) or isinstance(num, int)):
  return -1
 if not (isinstance(divisor, float) or isinstance(divisor, int)):
  return -1
 
# print(num)
# print(divisor)
 
 if num % divisor ==0:
#  print("true")
  return True
  
 else:
#  print("false")
  return False
   
check_divisibility(10, 2)
check_divisibility(7, 3)