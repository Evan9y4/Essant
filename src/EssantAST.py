# Essant's AST and printer


# Base class: Expression
class Expr:
    pass


# Base class: Statements
class Statement:
    pass


# Class for Literal values
class Literal(Expr):

    def __init__(self, value):
        self.value = value


# Class for Unary expressions
class Unary(Expr):

    def __init__(self, operator, value):
        self.operator = operator
        self.value = value


# Class for Binary expressions
class Binary(Expr):

    def __init__(self, left, operator, right):
        self.operator = operator
        self.left = left
        self.right = right


# Class for grouped expressions
class Grouping(Expr):

    def __init__(self, expression):
        self.expression = expression


# Class for expression statements
class Expression(Statement):

    def __init__(self, expression):
        self.expression = expression


# Class for print statements
class Print(Statement):

    def __init__(self, expression):
        self.expression = expression


# Class for variables as expressions. It 
class Variable(Expr):

    def __init__(self, name):
        self.name = name


# Class for assigning values to variables
class Assign(Expr):

    def __init__(self, name, value):
        self.name = name
        self.value = value


# Class for variables
class Var(Statement):

    def __init__(self, name, initialize):
        self.name = name
        self.initializer = initialize


# Class for block statements, not necessary but it just makes things easier.
class Block(Statement):

    def __init__(self, statements):
        self.statements = statements

# This is where we actually construct the printer
class ASTPrinter:

    def print(self, expression):

        # Literals
        if isinstance(expression, Literal):
            # Essant uses null instead of None, so this is just for consistency
            if expression.value is None:
                return "null"
            return str(expression.value)


        # Unary 
        elif isinstance(expression, Unary):
            return "(" + expression.operator.lexeme + " " + self.print(expression.value) + ")"


        # Binary
        elif isinstance(expression, Binary):
            return "(" + expression.operator.lexeme + " " + self.print(expression.left) + " " + self.print(expression.right) + ")"


        # Grouped
        elif isinstance(expression, Grouping):
            return "(group " + self.print(expression.expression) + ")"

        else:
            raise TypeError(f"Unknown expression type: {type(expression).__name__}")

