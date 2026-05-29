# Input:
# - số lượng phiếu đăng ký
# - chuỗi: họ tên | khóa học | mã học viên | email

# Output:
# - thông tin đã chuẩn hóa
# - thông báo lỗi nếu dữ liệu không hợp lệ

# Thuật toán:
# 1. nhập số lượng phiếu
# 2. kiểm tra số lượng hợp lệ
# 3. nhập từng phiếu
# 4. split("|") để tách dữ liệu
# 5. kiểm tra đủ 4 phần
# 6. chuẩn hóa dữ liệu
# 7. kiểm tra email và mã học viên
# 8. in kết quả

registration_count = int(input("Nhập số lượng phiếu đăng ký: "))

# kiểm tra số lượng hợp lệ
if registration_count <= 0:
    print("Số lượng phiếu đăng ký không hợp lệ")

else:

    for i in range(registration_count):

        print(f"\nPhiếu đăng ký {i + 1}")

        raw_data = input("Nhập thông tin: ")

        # tách dữ liệu
        parts = raw_data.split("|")

        # kiểm tra đủ 4 phần
        if len(parts) != 4:
            print("Dữ liệu đăng ký không hợp lệ. Bỏ qua phiếu này")
            continue

        # chuẩn hóa dữ liệu
        student_name = parts[0].strip().title()
        course_name = parts[1].strip().title()
        student_code = parts[2].strip().upper()
        email = parts[3].strip().lower()

        # kiểm tra email
        if "@" not in email:
            print("Email không hợp lệ. Bỏ qua phiếu này")
            continue

        # kiểm tra mã học viên
        if len(student_code) < 5:
            print("Mã học viên không hợp lệ. Bỏ qua phiếu này")
            continue

        # tạo mã xác nhận
        confirm_code = student_code + "_" + course_name.upper().replace(" ", "-")

        # in kết quả
        print("\n===== PHIẾU ĐĂNG KÝ ĐÃ CHUẨN HÓA =====")
        print("Học viên:", student_name)
        print("Khóa học:", course_name)
        print("Mã học viên:", student_code)
        print("Email:", email)
        print("Mã xác nhận:", confirm_code)