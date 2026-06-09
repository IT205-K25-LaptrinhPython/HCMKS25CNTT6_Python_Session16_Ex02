# 1. Tại sao new_prescription.append("Oresol") lại làm thay đổi cả yesterday_prescription? Bản chất của phép gán 
# new_prescription = old_prescription là gì?
# Bản chất: Trong Python, các biến bản chất là những cái "nhãn" (label/reference) trỏ đến các đối tượng lưu trong bộ 
# nhớ. Khi thực hiện phép gán new_prescription = old_prescription, Python không hề tạo ra một danh sách (list) mới. Nó 
# chỉ tạo ra một cái nhãn mới tên là new_prescription và gắn nó vào cùng một vùng bộ nhớ đang chứa danh sách thuốc của ngày hôm qua.
# Hậu quả: Hiện tượng này gọi là Aliasing (Tham chiếu chéo). Bất kỳ thay đổi 
# nào (như append, remove, pop) thông qua nhãn new_prescription thì cũng trực tiếp 
# làm thay đổi đối tượng gốc. Do đó, khi thêm "Oresol", danh sách duy nhất trong bộ 
# nhớ bị thay đổi, kéo theo việc in yesterday_prescription cũng thấy có "Oresol".

# 2. Các cách để tạo "bản sao" (copy) độc lập của List:
# Để tạo một danh sách mới hoàn toàn độc lập ở một vùng nhớ khác, có thể sử dụng các cách sau:
# Cách 1 - Dùng phương thức .copy(): new_prescription = old_prescription.copy() (Cách thông dụng và rõ nghĩa nhất).
# Cách 2 - Dùng Slicing: new_prescription = old_prescription[:]
# Cách 3 - Dùng hàm list(): new_prescription = list(old_prescription)
# Cách 4 - Dùng thư viện copy: import copy và sử dụng copy.deepcopy(old_prescription) (Đặc biệt cần thiết nếu trong List có chứa các List con hoặc Dictionary bên trong, tuy nhiên với list string đơn giản như bài này thì các cách trên là đủ).

# 3. Tại sao lệnh new_prescription[0].replace("Panadol", "Paracetamol") không có tác dụng?
# Trong Python, chuỗi (String) là kiểu dữ liệu Immutable (không thể thay đổi sau khi được tạo ra).
# Khi bạn gọi hàm .replace(), Python không đi vào chuỗi cũ để sửa từng chữ cái. Thay vào đó, nó tạo 
# ra và trả về một chuỗi hoàn toàn mới mang giá trị "Paracetamol". Tuy nhiên, do lập trình viên không 
# lấy biến nào để hứng (gán lại) cái chuỗi mới này, chuỗi mới sinh ra bị lơ lửng rồi biến mất, còn phần 
# tử ở vị trí số 0 của List thì vẫn đang trỏ về chuỗi "Panadol" cũ.

# 4. Cách sửa cú pháp cập nhật chuỗi:
# Cần phải lấy kết quả của hàm replace() và gán đè trở lại đúng vị trí index 0 của List



yesterday_prescription = ["Panadol", "Vitamin C", "Amoxicillin"]

def update_prescription(old_prescription):
    new_prescription = old_prescription.copy()
    
    new_prescription[0] = new_prescription[0].replace("Panadol", "Paracetamol")
    
    new_prescription.append("Oresol")
    
    return new_prescription
    
today_prescription = update_prescription(yesterday_prescription)

print("Đơn thuốc hôm qua:", yesterday_prescription)
print("Đơn thuốc hôm nay:", today_prescription)