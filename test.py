import os, sys # лишний импорт через запятую

def add_numbers(a: int, b: str) -> int: # неверная аннотация типов
    result = a + b  # type error
    return result

def insecure_function():
    password = "super_secret" # hardcoded secret
    os.system("ls " + password) # потенциальная уязвимость

def unused_vars_example():
     x  =  42   # лишние пробелы и плохой стиль
     y=13
     return x

class BadClass(   object ):  # странные пробелы
        def method( self ):
            print(  "Hello World!"  )

def long_line_example():
    print("Это очень длинная строка, которая должна превышать 79 символов, чтобы flake8 её заметил и выдал предупреждение о длине строки")

if __name__ == "__main__":
    print( add_numbers(1, "2") )
    insecure_function()
    unused_vars_example()
    BadClass().method()
    long_line_example()
