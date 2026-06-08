import math

# ĐÃ SỬA: Đồng bộ hóa toàn bộ key dữ liệu mẫu giống với logic của các hàm phía dưới
students_list = [
    {'id': 'SV01', 'name': 'Nguyen Van A', 'math': 8.5, 'physics': 7.0, 'chemistry': 9.0, 'gpa': 8.17, 'classification': 'Giỏi'},
    {'id': 'SV02', 'name': 'Tran Thi B', 'math': 6.5, 'physics': 8.0, 'chemistry': 7.0, 'gpa': 7.17, 'classification': 'Khá'},
    {'id': 'SV03', 'name': 'Hoang Van C', 'math': 4.5, 'physics': 6.0, 'chemistry': 9.5, 'gpa': 6.67, 'classification': 'Trung bình'}
]

def calculate_gpa(math_score, physics_score, chemistry_score):
    return round((math_score + physics_score + chemistry_score) / 3, 2)

def classify_academic_performance(gpa):
    if gpa < 5.0:
        return "Yếu"
    elif gpa < 7.0:
        return "Trung bình"
    elif gpa < 8.0:
        return "Khá"
    else:
        return "Giỏi"

def input_student_id(is_new=True):
    while True:
        student_id = input("Nhập mã sinh viên (Ví dụ: SV04): ").strip()
        if not student_id:
            print("Loi: Ma sinh vien khong duoc de trong!")
            continue
        
        if is_new:
            exists = any(student['id'].lower() == student_id.lower() for student in students_list)
            if exists:
                print(f"Loi: Ma sinh vien '{student_id}' da ton tai trong he thong!")
                continue
        return student_id

def input_student_name():
    while True:
        name = input("Nhập họ và tên sinh viên: ").strip()
        if not name:
            print("Loi: Ho ten sinh vien khong duoc de trong!")
            continue
        return name

def input_score(subject_name):
    while True:
        try:
            score_str = input(f"Nhập điểm môn {subject_name}: ").strip()
            score = float(score_str)
            if 0.0 <= score <= 10.0:
                return score
            else:
                print("Loi: Diem so phai nam trong khoan tu 0 den 10!")
        except ValueError:
            print("Loi: Dinh dang diem khong hop le! Vui long nhap so.")

def print_table_header():
    print("-" * 95)
    print(f"{'Mã SV':<10} | {'Họ và Tên':<25} | {'Toán':<8} | {'Lý':<8} | {'Hóa':<8} | {'Điểm TB':<10} | {'Xếp Loại':<10}")
    print("-" * 95)

def print_student_row(student):
    print(f"{student['id']:<10} | {student['name']:<25} | {student['math']:<8.1f} | {student['physics']:<8.1f} | {student['chemistry']:<8.1f} | {student['gpa']:<10.2f} | {student['classification']:<10}")

def display_students():
    if not students_list:
        print("\nThong bao: Hien tai danh sach sinh vien trong.")
        return
    
    print("\n" + "="*35 + " DANH SÁCH SINH VIÊN " + "="*39)
    print_table_header()
    for student in students_list:
        print_student_row(student)
    print("-" * 95)

def add_student():
    print("\n--- TIẾP NHẬN SINH VIÊN MỚI ---")
    student_id = input_student_id(is_new=True)
    name = input_student_name()
    math_score = input_score("Toán")
    physics_score = input_score("Lý")
    chemistry_score = input_score("Hóa")
    
    gpa = calculate_gpa(math_score, physics_score, chemistry_score)
    classification = classify_academic_performance(gpa)
    
    new_student = {
        'id': student_id,
        'name': name,
        'math': math_score,
        'physics': physics_score,
        'chemistry': chemistry_score,
        'gpa': gpa,
        'classification': classification
    }
    
    students_list.append(new_student)
    print(f"Thong bao: Da them thanh cong sinh vien {name} ({student_id}).")

def update_student():
    print("\n--- CẬP NHẬT KẾT QUẢ HỌC TẬP ---")
    if not students_list:
        print("Thong bao: Danh sach trong. Khong the cap nhat.")
        return
        
    student_id = input_student_id(is_new=False)
    
    found_student = None
    for student in students_list:
        if student['id'].lower() == student_id.lower():
            found_student = student
            break
            
    if found_student:
        print(f"Dang cap nhat diem cho SV: {found_student['name']}")
        new_math = input_score("Toán")
        new_physics = input_score("Lý")
        new_chemistry = input_score("Hóa")
        
        found_student['math'] = new_math
        found_student['physics'] = new_physics
        found_student['chemistry'] = new_chemistry
        found_student['gpa'] = calculate_gpa(new_math, new_physics, new_chemistry)
        found_student['classification'] = classify_academic_performance(found_student['gpa'])
        
        print(f"Thong bao: Cap nhat diem thanh cong cho sinh vien {found_student['name']}.")
    else:
        print(f"Loi: Khong tim thay sinh vien nao co ma: {student_id}")

def delete_student():
    print("\n--- XÓA SINH VIÊN KHỎI HỆ THỐNG ---")
    if not students_list:
        print("Thong bao: Danh sach trong. Khong the xoa.")
        return
        
    student_id = input_student_id(is_new=False)
    
    found_student = None
    for student in students_list:
        if student['id'].lower() == student_id.lower():
            found_student = student
            break
            
    if found_student:
        confirm = input(f"Xac nhan: Ban co chac chan muon xoa sinh vien '{found_student['name']}' khong? (Y/N): ").strip().upper()
        if confirm == 'Y':
            students_list.remove(found_student)
            print(f"Thong bao: Da xoa thanh cong sinh vien co ma {student_id}.")
        else:
            print("Thong bao: Da huy thao tac xoa.")
    else:
        print(f"Loi: Khong tim thay sinh vien co ma: {student_id}")

def search_student():
    print("\n--- TÌM KIẾM THÔNG TIN ---")
    if not students_list:
        print("Thong bao: Danh sach trong. Khong co du lieu tim kiem.")
        return
        
    print("1. Tìm chính xác theo mã sinh viên")
    print("2. Tìm gần đúng theo tên sinh viên")
    choice = input("Nhập lựa chọn tìm kiếm (1-2): ").strip()
    
    results = []

    if choice == '1':
        search_id = input("Nhập mã sinh viên cần tìm: ").strip().lower()
        results = [s for s in students_list if s['id'].lower() == search_id]
    elif choice == '2':
        pass
    else:
        print("Loi: Lua chon tim kiem khong hop le!")
        return
    if results:
        print(f"\nThong bao: Tim thay {len(results)} ket qua phu hop:")
        print_table_header()
        for student in results:
            print_student_row(student)
        print("-" * 95)
    else:
        print("Thong bao: Khong tim thay sinh vien nao khop voi thong tin can tim.")

def statistics_gpa():
    print("\n--- BÁO CÁO THỐNG KÊ HỌC LỰC ---")
    if not students_list:
        print("Thong bao: Danh sach trong. Khong co du lieu thong ke.")
        return
        
    stats = {"Giỏi": 0, "Khá": 0, "Trung bình": 0, "Yếu": 0}
    
    for student in students_list:
        performance = student['classification'] 
        if performance in stats:
            stats[performance] += 1
            
    print(f"{'Nhóm Học Lực':<15} | {'Số Lượng Sinh Viên':<20}")
    print("-" * 40)
    for rank, count in stats.items():
        print(f"{rank:<15} | {count:<20}")
    print("-" * 40)
    print(f"Tổng số lượng sinh viên hiện tại: {len(students_list)}")

def main():
    while True:
        choice = input('''
        ======= Quản lý sinh viên =======
        1. Hiển thị danh sách sinh viên
        2. Tiếp nhận sinh viên
        3. Cập nhật kết quả học tập
        4. Xóa sinh viên 
        5. Tìm kiếm sinh viên (id/Tên)
        6. Thống kê học lực
        7. Thoát
        =================================
        Nhập lựa chọn của bạn (1-7): ''').strip()
        match choice:  
            case '1':
                display_students()
            case '2':
                add_student()
            case '3':
                update_student()
            case '4':
                delete_student()
            case '5':
                search_student()
            case '6':
                statistics_gpa()
            case '7':
                print("\nTam biet! Cam on ban da su dung chuong trinh.")
                break
            case _:
                print("Loi: Lua chon khong hop le! Vui long nhap so tu 1 den 7.")

if __name__ == "__main__":
    main()
