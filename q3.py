def update_dictionary(dct, dct_key, dct_value):
 if not isinstance(dct, dict):
  return -1

# print(dct)

 for key, value in dct.items():
  if key == dct_key:
   print(dct[dct_key])
   dct[dct_key]=dct_value
 
# print(dct)
 return dct

update_dictionary({}, "name", "Alice")
update_dictionary({"age": 25}, "age", 26)