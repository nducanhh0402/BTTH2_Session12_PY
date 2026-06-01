saving_accounts = [
    {
        "account_id": "STK001",
        "customer_name": "Nguyễn Văn An",
        "balance": 50000000,
        "term_months": 6,
        "interest_rate": 6.5,
        "status": "active"
    },
    {
        "account_id": "STK002",
        "customer_name": "Trần Thị Bình",
        "balance": 120000000,
        "term_months": 12,
        "interest_rate": 7.2,
        "status": "active"
    }
]

while True:
    print("\n===== HỆ THỐNG QUẢN LÝ TÀI KHOẢN TIẾT KIỆM TECHBANK =====")
    print("1. Xem danh sách sổ tiết kiệm")
    print("2. Mở sổ tiết kiệm mới")
    print("3. Cập nhật thông tin sổ tiết kiệm")
    print("4. Tất toán hoặc xóa sổ tiết kiệm")
    print("5. Tính lãi dự kiến khi đến hạn")
    print("6. Kiểm tra điều kiện rút trước hạn")
    print("7. Thoát chương trình")
    
    choice = input("Vui lòng chọn chức năng (1-7): ").strip()
    
    if choice == "1":
        if len(saving_accounts) == 0:
            print("Danh sách sổ tiết kiệm hiện đang trống")
        else:
            print("\nDanh sách sổ tiết kiệm:")
            stt = 1
            for acc in saving_accounts:
                print(f"{stt}. Mã số: {acc['account_id']} | Khách hàng: {acc['customer_name']} | "
                      f"Số tiền gửi: {acc['balance']} | Kỳ hạn: {acc['term_months']} tháng | "
                      f"Lãi suất: {acc['interest_rate']}%/năm | Trạng thái: {acc['status']}")
                stt += 1

    elif choice == "2":
        acc_id = input("- Nhập mã sổ tiết kiệm: ").replace(" ", "").upper()
        
        is_duplicate = False
        for acc in saving_accounts:
            if acc["account_id"] == acc_id:
                is_duplicate = True
                break
        if is_duplicate:
            print("Mã số tiết kiệm đã tồn tại!")
            continue

        name = input("- Nhập tên khách hàng: ").strip()
        if name == "":
            print("Tên khách hàng không được để trống")
            continue

        balance_input = input("- Nhập số tiền gửi: ")
        if not balance_input.isdigit() or int(balance_input) <= 0:
            print("Số tiền gửi hoặc kỳ hạn không hợp lệ")
            continue
        balance = int(balance_input)

        term_input = input("- Nhập kỳ hạn gửi theo tháng: ")
        if not term_input.isdigit() or int(term_input) <= 0:
            print("Số tiền gửi hoặc kỳ hạn không hợp lệ")
            continue
        term = int(term_input)

        rate_input = input("- Nhập lãi suất năm: ")
        try:
            rate = float(rate_input)
            if rate <= 0:
                print("Lại suất không hợp lệ!")
                continue
        except ValueError:
            print("Lại suất không hợp lệ!")
            continue

        new_acc = {
            "account_id": acc_id,
            "customer_name": name,
            "balance": balance,
            "term_months": term,
            "interest_rate": rate,
            "status": "active"
        }
        saving_accounts.append(new_acc)
        print("Mở sổ tiết kiệm thành công!")

    elif choice == "3":
        acc_id = input("- Nhập mã số tiết kiệm cần cập nhật: ").replace(" ", "").upper()
        
        found_index = -1
        for i in range(len(saving_accounts)):
            if saving_accounts[i]["account_id"] == acc_id:
                found_index = i
                break
                
        if found_index == -1:
            print("Không tìm thấy mã số tiết kiệm")
            continue
            
        if saving_accounts[found_index]["status"] == "closed":
            print("Không thể thao tác với số tiết kiệm đã tất toán")
            continue

        new_name = input("- Nhập tên khách hàng mới: ").strip()
        if new_name == "":
            print("Tên khách hàng không được để trống")
            continue

        new_balance_input = input("- Nhập số tiền gửi mới: ")
        if not new_balance_input.isdigit() or int(new_balance_input) <= 0:
            print("Số tiền gửi hoặc kỳ hạn không hợp lệ")
            continue
        new_balance = int(new_balance_input)

        new_term_input = input("- Nhập kỳ hạn gửi theo tháng mới: ")
        if not new_term_input.isdigit() or int(new_term_input) <= 0:
            print("Số tiền gửi hoặc kỳ hạn không hợp lệ")
            continue
        new_term = int(new_term_input)

        new_rate_input = input("- Nhập lãi suất năm mới: ")
        try:
            new_rate = float(new_rate_input)
            if new_rate <= 0:
                print("Lại suất không hợp lệ!")
                continue
        except ValueError:
            print("Lại suất không hợp lệ!")
            continue

        saving_accounts[found_index]["customer_name"] = new_name
        saving_accounts[found_index]["balance"] = new_balance
        saving_accounts[found_index]["term_months"] = new_term
        saving_accounts[found_index]["interest_rate"] = new_rate
        print("Cập nhật thông tin sổ tiết kiệm thành công!")

    elif choice == "4":
        acc_id = input("- Nhập mã sổ tiết kiệm cần tất toán/xóa: ").replace(" ", "").upper()
        
        found_index = -1
        for i in range(len(saving_accounts)):
            if saving_accounts[i]["account_id"] == acc_id:
                found_index = i
                break
                
        if found_index == -1:
            print("Không tìm thấy mã số tiết kiệm")
            continue