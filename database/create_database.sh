#!/bin/bash

# Creates the expense_tracker database, user, and tables.
# Run from the database directory, or use: ./build.sh --createdb

echo 'Creating logs directory if it does not already exist...'
mkdir -p logs

d=$(date)
echo $d

echo "Running DB Version 1 create scripts..."
echo $d': Creating database...' | tee -a logs/create_database.log
mysql < db_version_1/create_database.sql 2>&1 | tee -a logs/create_database.log
echo $d': Creating user...' | tee -a logs/create_user.log
mysql < db_version_1/create_user.sql 2>&1 | tee -a logs/create_user.log
echo $d': Creating tables...' | tee -a logs/create_tables.log
mysql < db_version_1/create_tables.sql 2>&1 | tee -a logs/create_tables.log
echo $d': Inserting categories...' | tee -a logs/insert_categories.log
mysql < db_version_1/insert_categories.sql 2>&1 | tee -a logs/insert_categories.log
echo 'Done.'
