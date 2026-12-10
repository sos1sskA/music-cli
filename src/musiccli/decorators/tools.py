import functools

def log_calls(func):
    '''
    Декоратор: выводит в консоль инфу о каждом вызове функции
    '''
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        result = func(*args, **kwargs)
        print(f"[log] {func.__name__}(args={args}, kwargs={kwargs}) -> {result}\n")
        return result
    return wrapper


def count_calls(func):
    '''
    Декоратор: считает кол-во вызовов декорированной функции
    '''
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        wrapper.call_count += 1
        return func(*args, **kwargs)
    wrapper.call_count = 0
    return wrapper


def retry(times=3):
    '''
    Декоратор: повторяет вызов функции при возникновении
    ошибки
    '''
    def decorator(func):
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            last_exc = None
            for attempt in range(1, times + 1):
                try:
                    return func(*args, **kwargs)
                except Exception as e:
                    last_exc = e
                    print(f"[retry] {func.__name__}: попытка {attempt}/{times} не удалась: {e}")
            raise last_exc
        return wrapper
    return decorator
