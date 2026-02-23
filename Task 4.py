"""Small tasks."""

# 4.1
inventory = ["Smartphone", "Laptop", "Tablet", "Smartphone Case", "Laptop Charger", "Tablet Cover"]
print("Inventory length:", len(inventory))

print()
# 4.2
supplies = ("Paper", "Pens", "Stapler", "Notepad", "Markers")
print(supplies[2]) # 3rd tuple item
if "Sticky Notes" in supplies:
    print("There are sticky notes in supplies.")
else:
    print("Sticky notes are not in supplies.")

print()
# 4.4
def is_balanced(expr):
    stack = []
    pairs = {')': '(', '}': '{', ']': '['}

    for ch in expr:
        if ch in pairs.values():
            stack.append(ch) # Put all opening brackets into stack
        elif ch in pairs.keys():
            if not stack or stack[-1] != pairs[ch]: # Check matching bracket
                return False
            stack.pop() # Pop the last opening bracket if it matches the opposite closing bracket
    return not stack # Empty stack = balanced

# Test Cases
print(is_balanced("([{}])"))   
print(is_balanced("([)]"))     
print(is_balanced("((()))"))   
print(is_balanced("(()"))
# Extra test cases
print(is_balanced("{[()]}"))
print(is_balanced("{{}}"))
print(is_balanced("(((}])"))
