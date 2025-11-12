pip install "apache-airflow==2.7.1" --constraint https://raw.githubusercontent.com/apache/airflow/constraints-2.7.1/constraints-3.10.txt

- docker pull clickhouse/clickhouse-server #запуск сервера клика
- запуск клиента клика - docker exec -it some-clickhouse-server clickhouse-client



# connect to clickhouse DB - docker exec -it bigdata-clickhouse-1 clickhouse-client -u admin --password admin

# Raw данные → как файлы в HDFS (CSV/Parquet).

# Spark job → трансформирует и пишет в Hive external table (SQL-таблица, которая лежит в HDFS).

# Airflow task → выгружает из Hive таблицы в ClickHouse таблицы данные по выбору.


HDFS UI → http://localhost:9870

YARN UI (ResourceManager) → http://localhost:8088

DataNode UI → http://localhost:9864

Spark Master UI → http://localhost:8081

ClickHouse → http://localhost:8123 (HTTP), localhost:9001 (TCP native)


docker cp <hadoop-namenode>:/opt/hadoop-3.2.1/etc/hadoop D:\BigData\hadoop
