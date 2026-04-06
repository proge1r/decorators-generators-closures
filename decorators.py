import time




# 1. Декоратор для проверки аргументов функции: Создайте декоратор, проверяющий типы 
# аргументов функции. Если тип аргумента не соответствует ожидаемому, выбрасывается 
# исключение.


def check_types(*expected_types):
    def decorator(func):
        def wrapper(*args, **kwargs):
            for arg, expected in zip(args, expected_types):
                if not isinstance(arg, expected):
                    raise TypeError(f"Argument {arg} has a type {type(arg)} and it was expected {expected}")
            
            return func(*args, **kwargs)
        return wrapper
    return decorator

@check_types(int, int)
def add(a, b):
    return a + b

print(add(10, 20))







# 2. Декоратор для кэширования результатов: Напишите декоратор, который будет 
# кэшировать результаты функции. Если функция вызывается с одинаковыми доводами, 
# результат должен возвращаться из кэша, а не вычисляться повторно.


def cache_results(func):
    cache = {}

    def wrapper(*args):
        if args in cache:
            print(f"Cache: {args}")
            return cache[args]
        
        print(f"Calc: {args}")
        result = func(*args)
        cache[args] = result
        return result

    return wrapper


@cache_results
def long_task(n):
    time.sleep(2)
    return n * 2

print(long_task(5))
print(long_task(5))
print(long_task(10))








# 3. Декоратор контроля доступа (логин): Напишите декоратор, который проверяет, 
# авторизован ли пользователь. Если нет – выбрасывает исключение. В качестве 
# аргумента функция будет принимать информацию о пользователе.

def login_required(func):
    def wrapper(user, *args, **kwargs):
        if not user.get('is_logged_in'):
            raise PermissionError("Access Denied: Login required")
        
        return func(user, *args, **kwargs)
    return wrapper

admin = {'username': 'vboxdaniil', 'is_logged_in': True}
guest = {'username': 'david', 'is_logged_in': False}

@login_required
def get_secret_data(user):
    return f"Secret for {user['username']}: Docker is awesome!"

print(get_secret_data(admin))





# 4. Декоратор для повторного выполнения функции при выключении: Создайте декоратор, 
# который повторяет выполнение функции при возникновении исключения. Количество проб 
# и интервал между ними должны передаваться как параметры декоратора.

def retry(attempts, delay):
    def decorator(func):
        def wrapper(*args, **kwargs):
            last_exception = None
            
            for i in range(attempts):
                try:
                    return func(*args, **kwargs)
                except Exception as e:
                    last_exception = e
                    print(f"Try {i+1}/{attempts} failed. Retrying in {delay}s...")
                    time.sleep(delay)
            
            raise last_exception
        return wrapper
    return decorator

@retry(attempts=3, delay=2)
def unstable_network_call():
    print("Connecting...")
    raise ConnectionError("Server is down!")








