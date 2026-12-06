
#This file handles the environment, where variables created in Essant are stored to reference later.

#Imports
from EssantErrors import ErrorHandler


#Since runtime errors are completely unacceptable, failed variable lookups or declarations will have this special value
UNDEFINED_VALUE = object()


#The actual environment, stores the variables in a dictionary
class Environment:

    def __init__(self, error_handler, enclosing=None):

        #The dictionary
        self.values = {}

        #This allows for recursion in case the user puts variables inside variables. For example: "data = wind_speed + 30"
        #Which has a variable referencing a different variable.
        #Enclosing defaults to None.
        self.enclosing = enclosing

        #Handles errors to prevent runtime errors
        self.error_handler = error_handler


    #This method stores the variable in the dictionary
    def define(self, name, value):

        if name.lexeme in self.values:
            self.error_handler.error(f"[Line {name.line}] Variable '{name.lexeme}' is already declared in this scope!")
            return False

        self.values[name.lexeme] = value
        return True


    #This method is how variables are actually retreived
    def get(self, name):


        if name.lexeme in self.values:
            return self.values[name.lexeme]

        #Allows for recursion in case 
        if self.enclosing is not None:
            return self.enclosing.get(name)

        #If the code gets here, it could not find the specified variable
        self.error_handler.error(f"Undefined variable '{name.lexeme}'!")
        return UNDEFINED_VALUE


    #Allows for replacing the value of an already declared variable
    def assign(self, name, value):

        if name.lexeme in self.values:
            self.values[name.lexeme] = value
            return True

        if self.enclosing is not None:
            return self.enclosing.assign(name, value)

        #If the code gets here, it could not find the specified variable
        self.error_handler.error(f"Undefined variable '{name.lexeme}'!")
        return False