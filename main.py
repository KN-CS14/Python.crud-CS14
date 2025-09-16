from student import (
    create_student,
    read_all_students,
    read_student_by_id,
    update_student,
    delete_student,
    search_students,
    sort_students
)

def menu_loop():
    while True:
        print("\n=== Student Management (Modular) ===")
        print("1. Create")
        print("2. Read All")
        print("3. Read by ID")
        print("4. Update by ID")
        print("5. Delete by ID")
        print("6. Exit")
        print("7. Search")
        print("8. Sort")
        choice = input("เลือกเมนู : ").strip()

        try:
            if choice == "1": 
                name = input("ชื่อ : ")
                dept = input("สาขา : ")
                year = input("ปี : ")
                gpa = input("เกรดเฉลี่ย : ")
                print("เพิ่มแล้ว : ", create_student(name, dept, year, gpa))

            elif choice == "2":
                for s in read_all_students():
                    print(s)

            elif choice == "3":
                sid = int(input("ID : ").strip())
                s = read_student_by_id(sid)
                print(s or "ไม่พบข้อมูล")

            elif choice == "4":
                sid = int(input("ID : ").strip())
                print("ใส่คำว่างถ้าไม่อัปเดตฟิล์ดนั้น")
                name = input("ชื่อใหม่ : ").strip()
                dept = input("คณะ/แผนกใหม่ : ").strip()
                year_txt = input("ชั้นปีใหม่ : ").strip()
                gpa_txt = input("GPA ใหม่ : ").strip()

                fields = {}
                if name: fields["name"] = name
                if dept: fields["department"] = dept
                if year_txt:
                    try: 
                        fields["year"] = int(year_txt)
                    except ValueError: 
                        print("ชั้นปีต้องเป็นตัวเลข ข้ามฟิลด์นี้")
                if gpa_txt:
                    try: 
                        fields["gpa"] = float(gpa_txt)
                    except ValueError: 
                        print("GPA ต้องเป็นตัวเลข ข้ามฟิลด์นี้")
                
                updated = update_student(sid, **fields)
                print(updated or "ไม่พบข้อมูล")

            elif choice == "5":
                sid = int(input("ID : ").strip())
                print("ลบสำเร็จ" if delete_student(sid) else "ไม่พบข้อมูล")

            elif choice == "6":
                print("ออกจากโปรแกรม")
                break

        except ValueError:
            print("รูปแบบข้อมูลไม่ถูกต้อง (คาดว่าแปลงเป็นตัวเลขไม่สำเร็จ)")
        except Exception as e:
            print("เกิดข้อผิดพลาดไม่คาดคิด", e)

if __name__ == "__main__":
    menu_loop()