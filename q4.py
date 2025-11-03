def string_reverse(s):
 if not isinstance(s, str):
  return -1

# print(s)
 s=s[::-1]
# print(s)
 return s

string_reverse("Hello World")
string_reverse("Python")