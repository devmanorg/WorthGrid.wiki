***
```url
github.com/jmuriki/WorthGrid/wiki/Скрипт-WorthGrid#как-пользоваться-скриптом-wgpy
```
# Как пользоваться скриптом wg.py?
_Описанные ниже опции можно свободно комбинировать между собой._
***
```url
github.com/jmuriki/WorthGrid/wiki/Скрипт-WorthGrid#создание-отчёта
```
## Создание отчёта

Создать отчёт об отмеченных `Интерфейсах`, `Функциях`, `Историях` и `Анти-паттернах` можно с помощью специального скрипта:

`WorthGrid.wiki/scripts/`
```sh
python3 wg.py -h
```

***
```url
github.com/jmuriki/WorthGrid/wiki/Скрипт-WorthGrid#детализированный-отчёт
```
## Детализированный отчёт

Создать детализированный отчёт с пунктами проверки `Историй`:

`WorthGrid.wiki/scripts/`
```sh
python3 wg.py -d
```

***
```url
github.com/jmuriki/WorthGrid/wiki/Скрипт-WorthGrid#превью-отчёта
```
## Превью отчёта

Вывести в консоль превью отчёта можно с помощью скрипта с флагом `-p`:

`WorthGrid.wiki/scripts/`
```sh
python3 wg.py -p
```

***
```url
github.com/jmuriki/WorthGrid/wiki/Скрипт-WorthGrid#-наименование-отчёта
```
##  Наименование отчёта

Если хотите кастомизировать название отчёта на этапе создания, используйте скрипт с флагом `-n`:

`WorthGrid.wiki/scripts/`
```sh
python3 wg.py -n <кастомизированное название>
```

***
```url
github.com/jmuriki/WorthGrid/wiki/Скрипт-WorthGrid#cброс-чек-боксов
```
## Cброс чек-боксов

Сбросить отмеченные чек-боксы можно с помощью скрипта с флагом `-c`:

`WorthGrid.wiki/scripts/`
```sh
python3 wg.py -c
```

***
```url
github.com/jmuriki/WorthGrid/wiki/Скрипт-WorthGrid#cброс-любых-изменений
```
## Cброс любых изменений

Сбросить любые внесённые изменения, включая незапушенные коммиты, можно с помощью скрипта с флагом `-e:

`WorthGrid.wiki/scripts/`
```sh
python3 wg.py -e
```

***
```url
github.com/jmuriki/WorthGrid/wiki/Скрипт-WorthGrid#обновление-цс
```
## Обновление ЦС

Обновляйте репозиторий перед каждым использованием, так как ЦС находится в стадии активной разработки:

`WorthGrid.wiki/scripts/`
```sh
python3 wg.py -up
```

***
```url
github.com/jmuriki/WorthGrid/wiki/Скрипт-WorthGrid#контакты
```
# [[Контакты]]
Вопросы и предложения можно направлять [сюда](https://github.com/jmuriki/WorthGrid/wiki/Контакты).
