#Избыточный-try-except

***
Использовать try-except и исключения следует в тех случаях, когда нет более простых или встроенных способов справиться с возможной ошибкой.
***
```python

"""Как не надо"""

try:
    value = my_dict['key']
except KeyError:
    value = None


"""Как правильно"""

value = my_dict.get('key')
```
***
```python

"""Как не надо"""

def calculate(num1, num2):  
	try:  
		result = num1 + num2  
		return result  
	except TypeError:  
		logging.warning('Ошибка: данные должны быть числами.')  
  
  
print(calculate(1, '2'))


"""Как правильно"""

def calculate(num1, num2):
    if isinstance(num1, (int, float)) and isinstance(num2, (int, float)):
        result = num1 + num2
        return result
    else:
        logging.warning('Ошибка: данные должны быть числами.')


print(calculate(1, '2'))
```
***
