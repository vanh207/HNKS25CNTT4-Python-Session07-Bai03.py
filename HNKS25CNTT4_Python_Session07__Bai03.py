""" 
    Với vai trò là kỹ sư phần  mềm
        phân tích và thiết kế giải pháp
        Input:
            + Dữ liệu cố định nhân viên - raw_data
            + Nhập chức năng - Choose(Chỉ chọn từ 1 - 4)
            + Input ở chức năng 4: nhập mã nhân viên - input_id
        Output:
            + Chức năng 1:
                In ra chuỗi của raw_data
            + Chức năng 2:
                Sẽ in ra bản báo cáo và  
                Định dạng lại dữ liệu và 
            + Chức năng 3:
                In ra tông tin của nhân viên đố
                + Nếu không tìm ra được thì ta sẽ hiển thị "Không tìm thấy"
            + Chức năng 4: 
                + In ra thông báo đã sử dụng cho người dùng
        Đề xuất giải pháp:
            + Ở phần Menu ta sẽ dữ dụng  vòng while để cho người dùng nhập
            lựa chọn từ 1 -> 4: 
                Edge Cases 3: Nhập lựa chọn từ 5 trở lên
                => Sẽ thông báo cho người dùng chi nhập từ 1 ->4
            sẽ sử dụng match - case để bắt trường hợp người dùng 
            ở các case tương ứng ta sẽ in các báo cáo tương ứng
        Thiết kế thuật toán
            + Ở lúc vào ta sẽ khai báo biến cố định là raw_input do chưa học list nên sẽ 
            để thành chuỗi 
            + Để bắt đầu menu ta sẽ để vòng lặp while với Điều kiện True
                + in ra menu và cho người dùng lựa chọn chức năng từ 1 -> 4
                EDGE CASE 3: NHẬP LỰA CHỌN KHÁC MENU TRÊN 
                => Thông báo cho người dùng không được chọn từ 1-> 4 và cho người dùng nhập lại
                EDGE CASE CAO: Người dùng nhập dữ liệu sai:
                => Thông báo cho người dùng chọn sai dữ liệu và cho nhập lại
            + Chức năng 1: 
                + Sẽ lấy ra phần raw_input và in ra thông báo
            + Chức năng 2:  
                Sẽ tách ra từ nhân viên có trong raw_input
                và định dạng như sau
                    + ID, viết hóa toàn bộ
                    + Họ và tên: viết hóa chữ cái đầu tiên
                    + Phòng ban: Viết hoa toàn bộ
                    + Số điện thoại: 
                        Xóa dấu "-"
                        Nếu tất cả ký tự chỉ có là chữ số
                        => Ta sẽ che 6 chữ số đầu tiên bằng dấu *
                        Nếu có một ký tự trong số thì sẽ hiển thị là Invalid Format
                rồi bắt đầu in ra dạng báo cáo bằng f-string
            + Chức năng 3:
                + Cho người dùng nhập mã của nhân viên 
                + sẽ xóa khoảng trắng và chuẩn mã nhập đó thành chữ
                in hoa
                + so sánh với ID đã chuẩn hóa trong dữ liệu
                Trường hợp nếu nhập dữ khoảng trắng hoặc chữ
                thường thi vẫn sẽ tìm được nhân viên trong bảng đó
            + Chức năng 4: Thông báo cho người dùng và kết thúc chương trình
        CODE: 
"""
raw_data = " eMP-001; nguyen van a ;0987654321;sale | Emp-002; Tran Thi B; 0912-345-678 ; mkt | EMP-003 ; le van C ; 0988abc123 ; IT "
while True:
    try:
        choose = int(input(
        "===== HỆ THỐNG QUẢN LÝ NHÂN SỰ ===== \n"
        "1. Hiển thị chuỗi gốc dữ liệu gốc \n"
        "2. Chuẩn hóa dữ liệu và in báo cáo \n"
        "3. Tìm kiếm nhân viên theo mã ID \n"
        "4. Thoát chương trình \n"
        "Lựa chọn của bạn: "
        ))
    except:
        print("Dữ liệu nhập vào không hợp lệ !")
        continue 
    
    match choose:
        case 1:
            print()
            print("====== ĐẦU VÀO RAW_INPUT ======")
            print(raw_data)
            print()        
        case 2:
            bind = "*"*6
            line = ""
            seprerate = raw_data.split(" | ")
            for i in seprerate:
                seprerate_con = i.split(";")
                employee_id = seprerate_con[0].upper().strip()
                employee_name = seprerate_con[1].title().strip()
                employ_phone = seprerate_con[2].strip().replace("-", "")
                if (employ_phone.isdigit()):
                    bind_phone = bind + employ_phone[-3:]
                else:
                    bind_phone = "Invalid Format"
                employee_dept = seprerate_con[3].upper().strip()
                
                print()
                print(
                    f"Mã: {employee_id} \n"
                    f"Họ và tên: {employee_name} \n"
                    f"Số điện thoại: {bind_phone} \n"
                    f"Văn phòng: {employee_dept} \n"
                )
                print()
        case 3:
            id_employ_input = input("Vui lòng nhập mã nhân viên cần tìm: ").strip().upper()
            seprerate = raw_data.split(" | ")
            
            print("=== NHÓM NGƯỜI BẠN ĐÃ NHẬP ==== \n")
            for i in seprerate:
                seprerate_con = i.split(";")
                if(id_employ_input in seprerate_con[0].strip().upper()):
                    print(
                        f"Mã ID: {seprerate_con[0].strip().upper()} \n"
                        f"Họ và tên: {seprerate_con[1].strip().title()} \n"
                        f"Số điện thoại: {seprerate_con[2].strip().replace("-", "")} \n"
                        f"Văn phòng: {seprerate_con[3].strip().upper()} \n"
                    )
            
        case 4:
            print("Cam on vi da den :>")
            break
        case _:
            print("Bạn không được chọn ngoài từ 1 -> 4")
        
            
    

