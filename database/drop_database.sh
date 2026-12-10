#!/bin/bash

# Drops the expense_tracker database (and its tables) and user.
# Run from the database directory, or use: ./build.sh --dropdb

echo 'Creating logs directory if it does not already exist...'
mkdir -p logs

d=$(date)
echo $d

echo "Running DB Version 1 drop scripts..."
echo $d': Dropping database...' | tee -a logs/drop_database.log
mysql < db_version_1/drop_database.sql 2>&1 | tee -a logs/drop_database.log
echo $d': Dropping user...' | tee -a logs/drop_user.log
mysql < db_version_1/drop_user.sql 2>&1 | tee -a logs/drop_user.log
echo 'Done.'
