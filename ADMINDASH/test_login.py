from database.database import create_connection
from werkzeug.security import check_password_hash

conn = create_connection()
cursor = conn.cursor(dictionary=True)
cursor.execute('SELECT username, password, is_admin, is_enabled FROM client_table WHERE username = %s', ('admincreovibe@gmail.com',))
row = cursor.fetchone()
print('Row found:', row)
if row:
    print('Password check:', check_password_hash(row['password'], 'Admin@1234'))