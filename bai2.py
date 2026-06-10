"""
1. Tại sao new_prescription.append("Oresol")
   lại làm thay đổi cả yesterday_prescription
- Trong Python, List là kiểu dữ liệu Mutable (có thể thay đổi).
- Câu lệnh:
    new_prescription = old_prescription
    
  không tạo ra List mới.
- Nó chỉ tạo thêm một biến mới cùng trỏ tới
  một vùng nhớ chứa List ban đầu.
đều thay đổi.
Đây được gọi là Aliasing (tham chiếu cùng một đối tượng).


3. Tại sao replace() không có tác dụng?
String trong Python là Immutable (bất biến).

 Cách sửa
Phải gán kết quả replace() trở lại vị trí cần cập nhật:
Lúc này phần tử index 0 mới thực sự thay đổi.
"""
yesterday_prescription = [
    "Panadol",
    "Vitamin C",
    "Amoxicillin"
]
def update_prescription(old_prescription):
    new_prescription = old_prescription.copy()
    new_prescription[0] = (
        new_prescription[0].replace(
            "Panadol",
            "Paracetamol"
        ))

    new_prescription.append("Oresol")
    return new_prescription

today_prescription = update_prescription(yesterday_prescription)
print("Đơn thuốc hôm qua:", yesterday_prescription)
print("Đơn thuốc hôm nay:", today_prescription)