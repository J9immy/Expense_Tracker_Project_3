/* ******************************************
   Create the expense_tracker_user.
   The app connects as this user. It can only
   read and change data in expense_tracker.
********************************************/

CREATE USER IF NOT EXISTS 'expense_tracker_user'@'localhost';

GRANT USAGE ON *.* TO 'expense_tracker_user'@'localhost';
GRANT SELECT, INSERT, UPDATE, DELETE ON `expense\_tracker`.*
    TO 'expense_tracker_user'@'localhost';
    