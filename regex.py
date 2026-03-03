# 1
import re
pattern = r'^ab*$'
text = input()
if re.match(pattern, text):
    print("Match found")
else:
    print("No match")


# 2
import re
pattern = r'^ab{2,3}$'
text = input()
if re.match(pattern, text):
    print("Match found")
else:
    print("No match")


# 3
import re
pattern = r'[a-z]+_[a-z]+'
text = input()
print(re.findall(pattern, text))


# 4
import re
pattern = r'[A-Z][a-z]+'
text = input()
print(re.findall(pattern, text))


# 5
import re
pattern = r'^a.*b$'
text = input()
if re.match(pattern, text):
    print("Match found")
else:
    print("No match")


# 6
import re
text = input()
print(re.sub(r'[ ,.]', ':', text))


# 7
import re
text = input()
camel = re.sub(r'_([a-z])', lambda x: x.group(1).upper(), text)
print(camel)


# 8
import re
text = input()
print(re.split(r'(?=[A-Z])', text))


# 9
import re
text = input()
print(re.sub(r'(?<!^)(?=[A-Z])', ' ', text))


# 10
import re
text = input()
snake = re.sub(r'([A-Z])', r'_\1', text).lower().lstrip('_')
print(snake)