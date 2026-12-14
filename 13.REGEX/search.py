import re
text="I am learning python"
result=re.search("python",text)
if result:
    print("Match found")