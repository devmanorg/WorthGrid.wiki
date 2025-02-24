***
```url
github.com/jmuriki/WorthGrid/wiki/Exception-вместо-избирательной-обработки#использование-exception-вместо-избирательной-обработки-исключений
```
# Использование `Exception` вместо избирательной обработки исключений
- [ ] Анти-паттерн: Использование `Exception` вместо избирательной обработки исключений

_Не рекомендуется использовать базовое исключение `Exception` вместо того, чтобы избирательно и целенаправленно отлавливать и обрабатывать ошибки._

***
```url
github.com/jmuriki/WorthGrid/wiki/Exception-вместо-избирательной-обработки#пример
```
### Пример
- [ ] Пример

```python
"""Плохо"""
try:
    function()
except Exception as e:
   logging.error('Произошла ошибка!')


"""Хорошо"""
try:
    function()
except FileNotFoundError:
    logging.error('Файл не найден!')
except PermissionError:
    logging.error('Нет прав доступа к файлу!')


"""Приемлено"""
try:
    function()
except FileNotFoundError:
    logging.error('Файл не найден!')
except PermissionError:
    logging.error('Нет прав доступа к файлу!')
except Exception as e:
   logging.error('Произошла неожиданная ошибка!')
```

[[SOURCE CODE PY]]

[[SOURCE CODE PY#Бегло проследить поток исполнения программы]]

***
```url
github.com/jmuriki/WorthGrid/wiki/Exception-вместо-избирательной-обработки#контакты
```
# [[Контакты]]
Если не удалось найти ничего подходящего или есть идея по улучшению, [пиши сюда](https://github.com/jmuriki/WorthGrid/wiki/Контакты).
