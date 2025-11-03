def swap(x,y):
  x, y=y, x
  import numbers
  if isinstance(x, numbers.Number) and isinstance(y, numbers.Number):
      print("x=",x,"y=",y)
  else:
      return -1

swap ("Apple",10)
swap (9,17)