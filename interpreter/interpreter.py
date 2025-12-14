expression = input("Expression: ").strip()
x, operator, z = expression.split(" ")

operand_1 = float(x)
operand_2 = float(z)

# if operator == "+":
#     answer = operand_1 + operand_2
#     print(round(answer, 1))
# elif operator == "-":
#     answer = operand_1 - operand_2
#     print(round(answer, 1))
# elif operator == "/":
#     answer = operand_1 / operand_2
#     print(round(answer, 1))
# elif operator == "*":
#     answer = operand_1 + operand_2
#     print(round(answer, 1))
# else:
#     print("invalid Statement")


match operator:
    case "+":
        answer = operand_1 + operand_2
        print(round(answer, 1))
    case "-":
        answer = operand_1 - operand_2
        print(round(answer, 1))
    case "/":
        answer = operand_1 / operand_2
        print(round(answer, 1))
    case "*":
        answer = operand_1 * operand_2
        print(round(answer, 1))
    case _:
        print("invalid statement")
