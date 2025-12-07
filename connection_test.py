import pymysql

# =======================================================
# البيانات كما هي
# =======================================================
DB_CONFIG = {
    'host': 'localhost',
    'user': 'flask_user', # أو root
    'password': '123456', # كلمة المرور
    'database': 'machining_db'
}
# =======================================================

try:
    print("--- محاولة الاتصال بقاعدة البيانات باستخدام PyMySQL ---")
    
    conn = pymysql.connect(
        host=DB_CONFIG['host'],
        user=DB_CONFIG['user'],
        password=DB_CONFIG['password'],
        database=DB_CONFIG['database'],
        charset='utf8mb4',
        cursorclass=pymysql.cursors.DictCursor
    )
    
    print("✅ نجاح: تم الاتصال بقاعدة البيانات بنجاح!")
    
    cursor = conn.cursor()
    cursor.execute("SELECT COUNT(*) FROM clients")
    count = cursor.fetchone()[0]
    print(f"✅ نجاح: تم قراءة جدول clients. عدد السجلات: {count}")
    
    cursor.close()
    conn.close()

except pymysql.Error as err:
    print(f"❌ فشل: لم يتم الاتصال بقاعدة البيانات.")
    print(f"الخطأ الجذري: {err}")
    print("--- تحقق من كلمة المرور واسم المستخدم والـ MySQL Server ---")