from app.qa import answer

result = answer(
    "How many casual leaves are allowed?"
)

result1 = answer(
    "What is the minimum password length?"
)

result2 = answer(
    "How many work from home days are allowed?"
)
result3 = answer(
    "What is the CEO's favorite movie?"
)

print(result)
print(result1)
print(result2)
print(result3)