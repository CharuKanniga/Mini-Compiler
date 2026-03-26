import re

# ---------------- LEXICAL ANALYZER ----------------
keywords = ['int', 'float', 'if', 'else', 'while', 'return']
operators = ['+', '-', '*', '/', '=']
symbols = [';', ',', '(', ')', '{', '}']

def lexical_analyzer(code):
    tokens = re.findall(r'[A-Za-z]+|\d+|[+\-*/=;(),{}]', code)

    token_list = []
    token_info = []

    for token in tokens:
        if token in keywords:
            token_info.append((token, "Keyword"))
        elif token in operators:
            token_info.append((token, "Operator"))
        elif token in symbols:
            token_info.append((token, "Symbol"))
        elif token.isdigit():
            token_info.append((token, "Number"))
        else:
            token_info.append((token, "Identifier"))

        if token not in [';', ',']:
            token_list.append(token)

    return token_list, token_info


# ---------------- INFIX TO POSTFIX ----------------
def precedence(op):
    if op in ('+', '-'):
        return 1
    if op in ('*', '/'):
        return 2
    return 0

def infix_to_postfix(tokens):
    stack = []
    postfix = []

    for token in tokens:
        if token.isalnum():
            postfix.append(token)
        elif token == '(':
            stack.append(token)
        elif token == ')':
            while stack and stack[-1] != '(':
                postfix.append(stack.pop())
            stack.pop()
        else:
            while stack and precedence(stack[-1]) >= precedence(token):
                postfix.append(stack.pop())
            stack.append(token)

    while stack:
        postfix.append(stack.pop())

    return postfix


# ---------------- PARSE TREE ----------------
class Node:
    def __init__(self, value):
        self.value = value
        self.left = None
        self.right = None

def build_parse_tree(postfix):
    stack = []

    for token in postfix:
        node = Node(token)
        if token in ['+', '-', '*', '/']:
            node.right = stack.pop()
            node.left = stack.pop()
        stack.append(node)

    return stack[0]


# ---------------- PREFIX & POSTFIX ----------------
def prefix(node):
    if node:
        return node.value + ' ' + prefix(node.left) + prefix(node.right)
    return ''

def postfix_expr(node):
    if node:
        return postfix_expr(node.left) + postfix_expr(node.right) + node.value + ' '
    return ''


# ---------------- INTERMEDIATE CODE ----------------
temp_count = 1

def generate_intermediate(postfix):
    global temp_count
    stack = []
    tac = []

    for token in postfix:
        if token.isalnum():
            stack.append(token)
        else:
            op2 = stack.pop()
            op1 = stack.pop()
            temp = "t" + str(temp_count)
            temp_count += 1
            code = f"{temp} = {op1} {token} {op2}"
            tac.append(code)
            stack.append(temp)

    return tac


# ---------------- OPTIMIZATION ----------------
def optimize_code(tac):
    optimized = []
    values = {}

    for line in tac:
        parts = line.split()
        temp, op1, operator, op2 = parts[0], parts[2], parts[3], parts[4]

        if op1.isdigit() and op2.isdigit():
            if operator == '+':
                result = int(op1) + int(op2)
            elif operator == '-':
                result = int(op1) - int(op2)
            elif operator == '*':
                result = int(op1) * int(op2)
            elif operator == '/':
                result = int(op1) // int(op2)

            optimized.append(f"{temp} = {result}")
        else:
            expr = f"{op1} {operator} {op2}"
            if expr in values:
                optimized.append(f"{temp} = {values[expr]}")
            else:
                optimized.append(line)
                values[expr] = temp

    return optimized