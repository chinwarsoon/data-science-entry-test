def find_first_negative(lst):
 if not isinstance(lst, list):
#  print("Something is wrong.")
  return "Wrong Inputs"
 
 i = 0
 Find_Negative = False
 
 while i < len(lst):
  if (isinstance(lst[i],float) or isinstance(lst[i],int)):
   if lst[i]<0:
    Find_Negative= True
    return lst[i]
  i += 1
 
 if not Find_Negative:
  return "No Negatives"

print(find_first_negative("wrong input"))
print(find_first_negative([3, 5, -1, 7, -2, 8]))
print(find_first_negative([2, 10, 7, 0]))