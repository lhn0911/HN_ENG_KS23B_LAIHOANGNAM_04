import matplotlib.pyplot as plt
import os
import csv
import numpy as np

# đọc file


def load_data():
    bills = []
    if os.path.exists("data.csv"):
        with open("data.csv", newline='', encoding="utf-8") as f:
            reader = csv.DictReader(f)
            for row in reader:
                row["so_cu"] = int(row["so_cu"])
                row["so_moi"] = int(row["so_moi"])
                row["tieu_thu"] = int(row["tieu_thu"])
                row["thanh_tien"] = int(row["thanh_tien"])
                bills.append(row)
    return bills

# tính mức tiêu thụ


def calculate(so_cu, so_moi):
    tieu_thu = so_moi - so_cu
    thanh_tien = tieu_thu * 3000
    if tieu_thu < 100:
        muc = "Mức 1"
    elif tieu_thu < 200:
        muc = "Mức 2"
    else:
        muc = "Mức 3 (Cao)"
    return tieu_thu, thanh_tien, muc


# hiển thị danh sách
def show_bills(bills):
    if not bills:
        print("Danh sách trống.")
        return
    print(
        f"{'Mã CT':10} {'Chủ hộ':20} {'Số cũ':8} {'Số mới':8} {'Tiêu thụ':10} {'Thành tiền':10} {'Mức':10}")
    for b in bills:
        print(
            f"{b['ma_cong_to']:10} {b['chu_ho']:20} {b['so_cu']:8} {b['so_moi']:8} {b['tieu_thu']:10} {b['thanh_tien']:10} {b['muc_ap_dung']:10}")

# Lưu file vào csv


def save_data(bills):
    with open("data.csv", "w", newline='', encoding="utf-8") as f:
        fieldnames = ["ma_cong_to", "chu_ho", "so_cu",
                      "so_moi", "tieu_thu", "thanh_tien", "muc_ap_dung"]
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(bills)


def main():
    bills = load_data()

    while True:
        print("\n===== MENU =====")
        print("1. Hiển thị danh sách hóa đơn")
        print("2. Thêm chỉ số điện")
        print("3. Cập nhật hóa đơn")
        print("4. Xóa hóa đơn")
        print("5. Tìm kiếm hóa đơn")
        print("6. Sắp xếp")
        print("7. Thống kê")
        print("8. Vẽ biểu đồ")
        print("9. Lưu file CSV")
        print("0. Thoát")

        ch = input("Chọn chức năng: ")

        if ch == "1":
            print("\n===== DANH SÁCH HÓA ĐƠN =====")
            show_bills(bills)
        elif ch == "2":
            print("\n=== THÊM HÓA ĐƠN ===")
            ma = input("Mã công tơ: ")
            for b in bills:
                while b["ma_cong_to"] == ma:
                    print("Max công tơ đã tồn tại!! Nhập lại...")
                    ma = input("Mã công tơ: ")

            chu = input("Tên chủ hộ: ")
            so_cu = int(input("Số cũ: "))
            so_moi = int(input("Số mới: "))

            while so_moi < so_cu:
                print("Lỗi: Số mới không được nhỏ hơn số cũ!Vui lòng nhập lại!!")
                so_moi = int(input("Số mới: "))

            tieu_thu, thanh_tien, muc = calculate(so_cu, so_moi)

            bills.append({
                "ma_cong_to": ma,
                "chu_ho": chu,
                "so_cu": so_cu,
                "so_moi": so_moi,
                "tieu_thu": tieu_thu,
                "thanh_tien": thanh_tien,
                "muc_ap_dung": muc
            })

            print("Đã thêm thành công!")
        elif ch == "3":
            print("\n=== CẬP NHẬT HÓA ĐƠN ===")
            ma = input("Nhập mã công tơ: ")
            for b in bills:
                if b["ma_cong_to"] == ma:
                    print("Đã tìm thấy hóa đơn.")
                    results = [
                        b for b in bills
                        if ma == b["ma_cong_to"]
                    ]
                    show_bills(results)
                    so_moi = int(input("Nhập số mới: "))
                    while so_moi < b["so_cu"]:
                        print("Lỗi: Số mới không được nhỏ hơn số cũ!Nhập lại!!")
                        so_moi = int(input("Nhập số mới: "))

                    tieu, tien, muc = calculate(b["so_cu"], so_moi)
                    b["so_moi"], b["tieu_thu"], b["thanh_tien"], b["muc_ap_dung"] = so_moi, tieu, tien, muc
                    print("Cập nhật thành công!")

            print("Không tìm thấy hóa đơn.")
        elif ch == "4":
            print("\n=== XÓA HÓA ĐƠN ===")
            ma = input("Nhập mã công tơ: ")

            for b in bills:
                if b["ma_cong_to"] == ma:
                    confirm = input("Bạn có chắc muốn xóa? (y/n): ")
                    if confirm.lower() == "y":
                        bills.remove(b)
                        print("Đã xóa!")
            print("Không tìm thấy hóa đơn.")
        elif ch == "5":
            print("\n=== TÌM KIẾM HÓA ĐƠN === ")
            keyword = input("Nhập tên chủ hộ hoặc mã công tơ: ").lower()

            results = [
                b for b in bills
                if keyword in b["chu_ho"].lower() or keyword == b["ma_cong_to"]
            ]

            if not results:
                print("Không tìm thấy.")
            else:
                show_bills(results)
        elif ch == "6":
            print("\n1. Sắp xếp theo tiêu thụ giảm dần")
            print("2. Sắp xếp theo tên chủ hộ A-Z")
            ch = input("Chọn: ")

            if ch == "1":
                bills.sort(key=lambda x: x["tieu_thu"], reverse=True)
            else:
                bills.sort(key=lambda x: x["chu_ho"].lower())

            print("Đã sắp xếp!")
            print("\n===== DANH SÁCH HÓA ĐƠN =====")
            show_bills(bills)
        elif ch == "7":
            print("\n=== THỐNG KÊ TIÊU THỤ ===")
            muc1 = sum(1 for b in bills if b["muc_ap_dung"] == "Mức 1")
            muc2 = sum(1 for b in bills if b["muc_ap_dung"] == "Mức 2")
            muc3 = sum(1 for b in bills if "Mức 3" in b["muc_ap_dung"])

            print(f"Mức 1 (<100): {muc1}")
            print(f"Mức 2 (<200): {muc2}")
            print(f"Mức 3 (>=200): {muc3}")
        elif ch == "8":
            print("\n=== BIỂU ĐỒ THỐNG KÊ === ")
            muc1 = sum(1 for b in bills if b["muc_ap_dung"] == "Mức 1")
            muc2 = sum(1 for b in bills if b["muc_ap_dung"] == "Mức 2")
            muc3 = sum(1 for b in bills if "Mức 3" in b["muc_ap_dung"])

            labels = ["Mức 1", "Mức 2", "Mức 3"]
            values = [muc1, muc2, muc3]

            plt.pie(values, labels=labels, autopct="%1.1f%%")
            plt.title("Biểu đồ")
            plt.show()
        elif ch == "9":
            print("\n=== LƯU VÀO FILE CSV === ")
            save_data(bills)
            print("Đã lưu file CSV.")
        elif ch == "0":
            save_data(bills)
            print("Đã lưu!Thoát chương trình...")
            break
        else:
            print("Lựa chọn không hợp lệ!")


if __name__ == "__main__":
    main()
