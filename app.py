import sqlite3

# 1. دالة إنشاء المخزن
def create_database():
    conn = sqlite3.connect("institute_v2.db")
    cursor = conn.cursor()
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS students (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL,
        course TEXT NOT NULL,
        total_fee REAL NOT NULL,
        paid_fee REAL NOT NULL,
        remaining_fee REAL NOT NULL
    )
    """)
    conn.commit()
    conn.close()

# 2. دالة إضافة طالب
def add_student(name, course, total_fee, paid_fee):
    remaining_fee = total_fee - paid_fee
    conn = sqlite3.connect("institute_v2.db")
    cursor = conn.cursor()
    cursor.execute("""
    INSERT INTO students (name, course, total_fee, paid_fee, remaining_fee)
    VALUES (?, ?, ?, ?, ?)
    """, (name, course, total_fee, paid_fee, remaining_fee))
    conn.commit()
    conn.close()
    print(f"\n✅ تم تسجيل {name} بنجاح! المتبقي: {remaining_fee} جنيه.")

# 3. دالة دفع قسط جديد
def pay_installment(student_id, amount_paid_now):
    conn = sqlite3.connect("institute_v2.db")
    cursor = conn.cursor()
    cursor.execute("SELECT paid_fee, total_fee FROM students WHERE id = ?", (student_id,))
    student = cursor.fetchone()
    
    if student:
        current_paid = student[0]
        total_fee = student[1]
        new_paid_fee = current_paid + amount_paid_now
        new_remaining_fee = total_fee - new_paid_fee
        
        cursor.execute("""
        UPDATE students SET paid_fee = ?, remaining_fee = ? WHERE id = ?
        """, (new_paid_fee, new_remaining_fee, student_id))
        conn.commit()
        print(f"\n✅ تم التحديث بنجاح! المتبقي الجديد: {new_remaining_fee} جنيه.")
    else:
        print("\n❌ خطأ: هذا الرقم (ID) غير موجود في النظام!")
    conn.close()

# 4. دالة التقارير الذكية
def show_reports():
    conn = sqlite3.connect("institute_v2.db")
    cursor = conn.cursor()
    print("\n" + "="*40)
    print("      📊 تقارير المعهد المالية 📊")
    print("="*40)
    
    cursor.execute("SELECT id, name, remaining_fee FROM students WHERE remaining_fee > 0 ORDER BY name ASC")
    debtors = cursor.fetchall()
    
    print("\n⚠️ الطلاب المتأخرين عن السداد:")
    if debtors:
        for row in debtors:
            print(f"- الرقم: {row[0]} | الاسم: {row[1]} | المتبقي: {row[2]} جنيه")
    else:
        print("🎉 لا يوجد أي طالب متأخر!")
        
    cursor.execute("SELECT SUM(paid_fee) FROM students")
    total_in_safe = cursor.fetchone()[0]
    print("-"*40)
    print(f"💰 إجمالي قروش الخزينة الحالية: {total_in_safe if total_in_safe else 0} جنيه")
    print("="*40 + "\n")
    conn.close()

# --- 🚀 المحرك التفاعلي الرئيسي للبرنامج 🚀 ---
create_database() # نضمن أن الجدول مبني أولاً

while True:
    print("\n--- 🏢 نظام إدارة أقساط المعهد ---")
    print("1. تسجيل طالب جديد")
    print("2. دفع قسط لطالب حالي")
    print("3. عرض التقارير المالية والجرد")
    print("4. إغلاق البرنامج")
    
    choice = input("الرجاء اختيار رقم العملية (1-4): ")
    
    if choice == "1":
        name = input("ادخل اسم الطالب: ")
        course = input("ادخل اسم الكورس: ")
        total = float(input("ادخل إجمالي رسوم الكورس: "))
        paid = float(input("ادخل المبلغ المدفوع حالياً: "))
        add_student(name, course, total, paid)
        
    elif choice == "2":
        student_id = int(input("ادخل رقم الطالب (ID): "))
        amount = float(input("ادخل مبلغ القسط المراد دفعه هسي: "))
        pay_installment(student_id, amount)
        
    elif choice == "3":
        show_reports()
        
    elif choice == "4":
        print("\n👋 تم إغلاق البرنامج بنجاح. مع السلامة!")
        break # يكسر الحلقة التكرارية ويقفل الشاشة السوداء
    else:
        print("\n❌ خيار خاطئ! الرجاء إدخال رقم من 1 إلى 4.")
