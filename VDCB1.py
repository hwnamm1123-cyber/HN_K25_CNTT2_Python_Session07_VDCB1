student_name = '  nguYEn vAn a  '
student_code = '  rk-001-python  '
email = '  Student01@GMAIL.COM  '

# xóa khoảng trắng và viết hoa chữ cái đầu 
student_name = student_name.strip().title()

# xóa khoảng trăng và viết hoa toàn bộ
student_code = student_code.strip().upper()

# xóa khaongr trắng và viết thường
email = email.strip().lower()

# print
print("Họ tên:", student_name)
print("Mã học viên:", student_code)
print("Email:", email)