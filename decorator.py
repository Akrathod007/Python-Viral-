# def decorator_function(original_fun):
#     def wrapper():
#         print("Before Function Call")
#         original_fun()
#         print("After Function Call")

#     return wrapper


# @decorator_function
# def display():
#     print("Display Function")


# # decorated = decorator_function(display)
# # decorated()

# display()


# @decorator_function
# def bye():
#     print("Bye Function")


# bye()


def decorator_function(original_function):
    def wrapper(*args, **kargs):
        print("Before Call")
        original_function(*args, **kargs)
        print("After Call")

    return wrapper


@decorator_function
def add(a, b):
    print(a + b)


add(10, 20)


@decorator_function
def mul(a, b, c):
    print(a * b * c)


mul(2, 4, 5)


def decorator_function2(original_function):
    def wrapper(*args, **kargs):
        print("Before Call")
        result = original_function(*args, **kargs)
        return result
        print("After Call")

    return wrapper


@decorator_function2
def sub(a, b):
    return a - b


print(sub(10, 2))


def login_required(func):

    def wrapper():

        logged_in = False

        if logged_in:
            func()
        else:
            print("Please Login First")

    return wrapper


@login_required
def dashboard():
    print("Welcome to Dashboard")


dashboard()


def loginRequired(func):
    def inner(*args, role):
        if role in args:
            print("authorized access:")
            func(args, role=role)
        else:
            print("unauthorized access:")

    return inner


@loginRequired
def accessHomePage(*args, role):
    print("accessing home page by", role)


accessHomePage("admin", "manager", "user", role="abcd")


@loginRequired
def accessCartPage(*args, role):
    print("accesing cart by", role)


accessCartPage("user", "admin", role="user")


def check(func):
    def inner(name, **kwargs):
        if len(kwargs) < 3:
            print("not all marks given")
            return
        else:
            func(name, **kwargs)

    return inner


@check
def grade(name, **kwargs):
    print("grade..")


grade("amit", maths=80, science=90, english=70)  # grade
grade("amit", maths=80)  # grade


def star(fun):
    def wrapper():
        print("**********")
        fun()
        print("**********")

    return wrapper


def hash(fun):
    def wrapper():
        print("##########")
        fun()
        print("##########")

    return wrapper


@star
@hash
def display():
    print("Hello")


display()
