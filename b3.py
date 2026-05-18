# (1) Phân tích và thiết kế giải pháp (Bắt buộc)
# Phân tích Input/Output: Xác định rõ dữ liệu đầu vào và định dạng đầu ra.
#     Input: Họ và tên bệnh nhân - str
#            Tuổi của bệnh nhân - int

#     Output: Nếu hợp lệ => in phiếu khám: Họ và tên - Tuổi - Kết quả phân luồng
#             Nếu không hợp lệ = Thông báo lỗi: "LỖI: Tên không hợp lệ hoặc Tuổi nằm ngoài phạm vi con người (0-150)!"

# Đề xuất giải pháp: Sử dụng cấu trúc điều kiện (if-elif-else), điều kiện lồng nhau hoặc toán tử logic để vừa kiểm tra lỗi vừa phân luồng.
#     Ta sẽ chia ra thành 2 trường hợp lớn:
#         Nếu dữ liệu không hợp lệ: In ra thông báo lỗi
#         Nếu dữ liệu hợp lệ lại chia thành các trường hợp nhỏ
#             Nếu bệnh nhân < 6 tuổi hoặc > 80 tuổi thì được ưu tiên
#             Ngược lại thì đợi tới lượt khám

# Thiết kế thuật toán: Viết Pseudocode hoặc mô tả lưu đồ luồng chương trình (kiểm tra lỗi → phân luồng → in phiếu).
#     Nhập tên bệnh nhân
#     Nhập tuổi bệnh nhân

#     Kiểm tra dữ liệu: Tên trống hoặc tuổi bất thường thì in ra thông báo lỗi

#     Nếu tuổi < 6: Ưu tiên
#     Nếu tuổi >= 80: ưu tiên

#     Trường hợp còn lại: Khám thường


# (2) Triển khai code
# Viết source code Python hoàn chỉnh.
# Xử lý triệt để các trường hợp lỗi (Edge cases):
# Tên bệnh nhân bỏ trống hoặc chỉ toàn khoảng trắng.
# Tuổi âm hoặc tuổi không hợp lý (> 150).
# Nếu phát hiện dữ liệu không hợp lệ → In cảnh báo lỗi và không in phiếu khám.
# Code phải chạy đúng với các kịch bản kiểm thử (test cases).

name = input('Nhập tên bệnh nhân: ')
age = int(input('Nhập tuổi bệnh nhân: '))

if name.strip() == '' or age < 0 or age > 150:
    print("LỖI: Tên không hợp lệ hoặc Tuổi nằm ngoài phạm vi con người (0-150)!")

else:
    if age < 6:
        result = 'ƯU TIÊN: Bệnh nhi - Chuyển thẳng phòng khám Nhi.'
    elif age >= 80:
        result = 'ƯU TIÊN: Người cao tuổi - Hỗ trợ xe lăn, chuyển phòng khám Lão khoa.'
    else:
        result = 'KHÁM THƯỜNG: Vui lòng lấy số thứ tự và chờ tới lượt tại sảnh.'
    print(f'Họ tên bệnh nhân: {name} - Tuổi {age} - Phân luồng kết quả {result}')