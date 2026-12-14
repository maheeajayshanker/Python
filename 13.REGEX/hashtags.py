import re

text = "Learning #Python #Django #Programming"

hashtags = re.findall(r"#\w+", text)

print(hashtags)

# ['#Python', '#Django', '#Programming']
