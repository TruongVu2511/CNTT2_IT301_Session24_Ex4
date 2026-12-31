
"""Chương trình menu dòng lệnh nhập lô mã đơn Ahamove. Chạy: python main.py"""
from nhap_lo import make_stock, parse_batch, first_duplicate, import_batch, position_of


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== AHAMOVE - NHẬP LÔ MÃ ĐƠN =====")
    print("1. Xem các mã đã nhập")
    print("2. Kiểm tra lô")
    print("3. Nhập lô")
    print("4. Tra một mã")
    print("5. Thoát")


def main():
    """Vòng lặp menu: đọc lựa chọn 1-5; lỗi dữ liệu in "Lỗi: <thông báo>". Giữ tập known và từ điển positions song song với list stock."""

    # Khởi tạo danh sách mã đã có
    stock = make_stock()

    # Tạo tập hợp các mã đã có để kiểm tra trùng
    known = set(stock)

    # Tạo từ điển lưu mã và vị trí của mã
    positions = {}

    for index, code in enumerate(stock, start=1):
        positions[code] = index

    while True:
        show_menu()
        choice = input("Chọn chức năng (1-5): ").strip()

        # Chức năng 1: Xem các mã đã nhập
        if choice == "1":
            for index, code in enumerate(stock, start=1):
                print("%d. %s" % (index, code))

            print("Có %d mã" % len(stock))

        # Chức năng 2: Kiểm tra lô
        elif choice == "2":
            try:
                text = input("Các mã (cách nhau bởi dấu phẩy): ")
                codes = parse_batch(text)

                duplicate = first_duplicate(codes)

                if duplicate is None:
                    print("Lô %d mã: không có mã lặp" % len(codes))
                else:
                    first, repeated = duplicate
                    code = codes[repeated - 1]

                    print(
                        "Lô %d mã: mã thứ %d lặp lại mã thứ %d (%s)"
                        % (len(codes), repeated, first, code)
                    )

            except ValueError as error:
                print("Lỗi: " + str(error))

        # Chức năng 3: Nhập lô
        elif choice == "3":
            try:
                text = input("Các mã (cách nhau bởi dấu phẩy): ")

                # Phải kiểm tra và chuẩn hóa toàn bộ lô trước khi nhập
                codes = parse_batch(text)

                added, skipped = import_batch(stock, known, codes)

                # Cập nhật vị trí cho các mã mới thêm vào
                for index, code in enumerate(stock, start=1):
                    if code not in positions:
                        positions[code] = index

                print("Đã nhập %d mã, bỏ %d mã trùng" % (
                    added, len(skipped)
                ))

                if skipped:
                    print("Mã bị bỏ: " + ", ".join(skipped))

            except ValueError as error:
                print("Lỗi: " + str(error))

        # Chức năng 4: Tra một mã
        elif choice == "4":
            try:
                text = input("Mã cần tra: ")

                index = position_of(positions, text)
                code = text.strip().upper()

                if index is None:
                    print("Chưa có mã " + code)
                else:
                    print("Mã %s ở vị trí %d" % (code, index))

            except ValueError as error:
                print("Lỗi: " + str(error))

        # Chức năng 5: Thoát
        elif choice == "5":
            print("Hệ thống có %d mã. Tạm biệt!" % len(stock))
            break

        # Lựa chọn không hợp lệ
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    main()
