#!/bin/bash
set -e

echo "Ожидание запуска MS SQL Server..."
until /opt/mssql-tools/bin/sqlcmd -S db -U sa -P "$SA_PASSWORD" -Q "SELECT 1" > /dev/null 2>&1; do
  sleep 5
done

echo "Создание базы данных reactbacktest_db, если не существует..."
/opt/mssql-tools/bin/sqlcmd -S db -U sa -P "$SA_PASSWORD" -Q "IF NOT EXISTS (SELECT name FROM sys.databases WHERE name = N'reactbacktest_db') CREATE DATABASE reactbacktest_db;"

echo "База данных готова."