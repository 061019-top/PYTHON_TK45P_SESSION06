# Câu 1: Khởi động - Tính tiền thanh toán (3 điểm) 
# Viết chương trình tính tiền mua hàng cho khách.
# Yêu cầu người dùng nhập vào Đơn giá của một sản phẩm và Số lượng mua.
# Tính Tổng tiền = Đơn giá * Số lượng.
# Áp dụng logic khuyến mãi:
# Nếu Tổng tiền >= 1.000.000, giảm giá 10% trên Tổng tiền.
# Nếu Tổng tiền < 1.000.000, không giảm giá.
# In ra màn hình số tiền cuối cùng khách phải thanh toán.

gia_sp = int(input("Mời bạn nhập giá sản phẩm "))
so_luong_sp = int(input("Mời bạn nhập số lượng sản phẩm "))
tong_tien = gia_sp * so_luong_sp
if tong_tien >= 1000000:
    tong_tien = tong_tien * 0.9
elif tong_tien < 1000000:
    print("Không được giảm giá")
print(f"Tổng số tiền phải thanh toán là: {tong_tien:,}")

# Câu 2: Vận dụng - Hệ thống đăng nhập bảo mật (4 điểm) 
# Mô phỏng chức năng đăng nhập trước khi vào phần mềm. Giả sử mật khẩu đúng được lưu sẵn trong một biến là 123456.
# Sử dụng vòng lặp để yêu cầu người dùng nhập mật khẩu.
# Nếu nhập đúng, in ra "Đăng nhập thành công!" và kết thúc chương trình.
# Nếu nhập sai, in ra "Mật khẩu sai, vui lòng nhập lại!".
# Ràng buộc: Khách hàng chỉ được phép nhập sai tối đa 3 lần. Nếu quá 3 lần, in ra thông báo "Tài khoản đã bị khóa!" và buộc thoát chương trình.

mat_khau = 123456
luot = 0
while luot < 3 :
    input_mat_khau =int(input("Mời bạn nhập mật khẩu "))
    if input_mat_khau == mat_khau:
        print("Bạn đã đăng nhập thành công")
        break
    else:
        print("Mật khẩu sai vui lòng nhập lại")
    luot = luot + 1
    if luot == 3:
        print("Bạn đã nhập quá 3 lần tài khoản bị khoá ")
        break

# Câu 3: Nâng cao - Thống kê lô hàng nhập (3 điểm) 
# Giả sử thủ kho đang kiểm đếm một lô hàng gồm nhiều thùng. Hãy viết chương trình cho phép thủ kho nhập liên tục số lượng sản phẩm của từng thùng vào hệ thống.
# Khai báo các biến cần thiết để lưu trữ Tổng số lượng sản phẩm và Số thùng hàng hợp lệ.
# Sử dụng vòng lặp để cho phép người dùng nhập liên tục số lượng của từng thùng.
# Quy tắc xử lý:
# Nếu nhập vào số âm (< 0): In ra "Số lượng không hợp lệ, bỏ qua thùng này!" (Không cộng dồn).
# Nếu nhập vào số 0: Chương trình hiểu là đã kiểm đếm xong và kết thúc quá trình nhập (Sử dụng lệnh break).
# Nếu nhập vào số dương (> 0): Cộng dồn số lượng sản phẩm và tăng biến đếm số thùng hàng.
# Khi kết thúc vòng lặp, in ra màn hình:
# Tổng số thùng hàng hợp lệ đã đếm.
# Tổng số lượng sản phẩm thu được.

tong_sl_sp = 0
tong_sl_thung_hang = 0
thung_hang = int(input("Nhập số lượng thùng hàng "))
for i in range(1,thung_hang+1):
    soluonghang =int(input(f"Mòi bạn nhập số lượng cho thùng hàng số {i} "))
    if soluonghang < 0:
        print("Số lượng không hợp lệ, bỏ qua thùng này!")
        continue
    if soluonghang > 0:
        tong_sl_sp = tong_sl_sp + soluonghang
        tong_sl_thung_hang = tong_sl_thung_hang + 1
        print()
        print(f"Tổng số thùng hàng hợp lệ là {tong_sl_thung_hang}")
        print(f"Tổng số sản phẩm thu được là {tong_sl_sp}")
    if soluonghang == 0:
        print()
        print(f"Tổng số thùng hàng hợp lệ là {tong_sl_thung_hang}")
        print(f"Tổng số sản phẩm thu được là {tong_sl_sp}")
        break

