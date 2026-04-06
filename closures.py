# 9. Напишите замыкание, позволяющее вызвать переданную функцию не более n раз. После превышения лимита возвращается ошибка или сообщение.
def limit_calls(func, n):
    calls = 0
    def wrapper(*args, **kwargs):
        nonlocal calls
        if calls < n:
            calls += 1
            return func(*args, **kwargs)
        return "Error: Call limit reached"
    return wrapper



# 10. Создайте замыкание, которое принимает список чисел и возвращает проверяющую функцию, принадлежит ли число этому списку.
def make_membership_checker(numbers_list):
    numbers_set = set(numbers_list)
    def checker(n):
        return n in numbers_set
    return checker




# 11. Напишите замыкание, принимающее шаблон строки и возвращающее функцию, форматирующую строку по этому шаблону.
def make_formatter(template):
    def formatter(**kwargs):
        return template.format(**kwargs)
    return formatter

# 12. Создайте замыкание, принимающее число и возвращающее разницу между этим числом и предыдущим вызовом функции.
def diff_from_last():
    last_value = None
    def wrapper(current_value):
        nonlocal last_value
        if last_value is None:
            last_value = current_value
            return 0
        diff = current_value - last_value
        last_value = current_value
        return diff
    return wrapper

# 13. Напишите замыкание, которое вычисляет, сколько раз функция была вызвана с каждым уникальным аргументом.
def count_arg_calls(func):
    stats = {}
    def wrapper(arg):
        stats[arg] = stats.get(arg, 0) + 1
        print(f"Arg {arg} called {stats[arg]} times")
        return func(arg)
    return wrapper
