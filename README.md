<p align="right"><a href="README.en.md">English</a></p>

# CRM + ERP · объединение клиентов без дублей

Python-проект объединяет записи из CRM и ERP по совпадающим нормализованным телефонам и адресам. Он учитывает транзитивные связи, исключает общие контакты и сохраняет имя из наиболее свежей записи.

```mermaid
flowchart LR
    A["CRM и ERP"] --> B["Нормализация и дедупликация"]
    B --> C["Граф общих контактов"]
    C --> D["Группы клиентов"]
    D --> E["JSON: суммы, источники и статистика"]
```

## Демонстрация без сети

```sh
python3 merge.py --demo
python3 -m unittest -v
```

В примере используются вымышленные контакты. Две записи одного клиента дают итог 400. Вторая группа остаётся отдельной, дубли страниц и спам не попадают в результат.

```sh
docker build -t crm-merge-demo .
docker run --rm --network none crm-merge-demo
docker run --rm --network none crm-merge-demo python -B -m unittest -v
```

## Адаптер API

Для запуска `python3 merge.py` с API передайте `API_BASE_URL` и `API_TOKEN` через окружение. `MIN_AMOUNT` задаёт порог итоговой суммы. `python3 server.py` отдаёт JSON на локальном HTTP-адресе с кешем в 30 секунд.
