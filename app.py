from flask import Flask, render_template, request, redirect, url_for, session
import pymysql
# قم بتعطيل هذا السطر ما لم تكن تستخدم Flask-SQLAlchemy
# pymysql.install_as_MySQLdb()
from forms import ClientForm

# =======================
# إعدادات قاعدة البيانات
# =======================
DB_CONFIG = {
    'host': 'localhost',
    'user': 'flask_user',
    'password': '123456',
    'database': 'machining_db'
}

# =======================
# إنشاء تطبيق Flask
# =======================
app = Flask(__name__)
app.config['SECRET_KEY'] = 'konafaaa34'  # مفتاح سري مطلوب لـ Flask-WTF

# =======================
# دالة الاتصال بقاعدة البيانات
# =======================
def get_db_connection():
    """ينشئ اتصال جديد بقاعدة البيانات باستخدام PyMySQL"""
    conn = pymysql.connect(
        host=DB_CONFIG['host'],
        user=DB_CONFIG['user'],
        password=DB_CONFIG['password'],
        database=DB_CONFIG['database'],
        charset='utf8mb4',
        cursorclass=pymysql.cursors.DictCursor # لقراءة النتائج كقاموس
    )
    # إعداد الترميز لضمان عمل اللغة العربية
    cursor = conn.cursor()
    cursor.execute("SET NAMES utf8mb4")
    cursor.execute("SET CHARACTER SET utf8mb4")
    cursor.close()
    return conn

# =======================
# مسار إضافة عميل جديد
# =======================
@app.route('/new_client', methods=['GET', 'POST'])
def new_client():
    form = ClientForm()
    message = None

    if form.validate_on_submit():
        name = form.client_name.data
        phone = form.phone_number.data
        notes = form.notes.data

        try:
            conn = get_db_connection()
            cursor = conn.cursor()
            query = "INSERT INTO clients (client_name, phone_number, notes) VALUES (%s, %s, %s)"
            cursor.execute(query, (name, phone, notes))
            conn.commit()
            cursor.close()
            conn.close()
            message = "تم ترحيل بيانات العميل بنجاح!"
            form.client_name.data = ''
            form.phone_number.data = ''
            form.phone_confirm.data = ''
            form.notes.data = ''

        
        # 💥💥💥 تعديل كتلة معالجة الأخطاء (Exception Handling) 💥💥💥
        except pymysql.Error as err:
            # التحقق من نوع الخطأ: 1062 هو خطأ تكرار القيمة (Duplicate Entry)
            if err.args[0] == 1062:
                message = "❌ فشل الترحيل: رقم الهاتف المُدخل موجود بالفعل لعميل آخر. الرجاء إدخال رقم مختلف."
            else:
                # عرض رسالة خطأ تقنية لأي خطأ آخر غير متوقع
                message = f"حدث خطأ غير متوقع في قاعدة البيانات: {err}" 
                
    return render_template('client_form.html', form=form, message=message)

# =======================
# مسار اختبار الاتصال بقاعدة البيانات
# =======================
@app.route('/test_db')
def test_db():
    try:
        conn = get_db_connection()
        cursor = conn.cursor() # استخدام مؤشر عادي هنا يكفي
        cursor.execute("SELECT id, client_name, phone_number, created_at FROM clients")
        # في هذا السياق (PyMySQL) يمكنك جلب النتائج مباشرة دون dictionary=True في المؤشر
        clients = cursor.fetchall() 
        cursor.close()
        conn.close()

        output = "<h1>تم الاتصال بنجاح. قائمة العملاء:</h1>"
        if not clients:
            output += "<p>لا يوجد عملاء بعد. استخدم /new_client للإضافة.</p>"
        else:
            # عرض البيانات كصفوف tuple (لأننا استخدمنا مؤشر عادي)
            output += "<ul>"
            for c in clients:
                output += f"<li>ID: {c[0]}, الاسم: {c[1]}, الهاتف: {c[2]}, تاريخ: {c[3]}</li>"
            output += "</ul>"
            
        return output

    # 💥💥💥 تم تعديل هنا: pymysql.Error بدلاً من pymysql.connector.Error 💥💥💥
    except pymysql.Error as err:
        return f"<h1>فشل الاتصال!</h1><p>الخطأ: {err}</p>"
        
# =======================
# تشغيل السيرفر
# =======================
if __name__ == '__main__':
    # أزل use_reloader=False لأنه يمنع التحديث التلقائي
    app.run(debug=True, host='127.0.0.1', port=5001)