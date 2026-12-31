
"""Chương trình menu dòng lệnh đối chiếu hai lời giải ở kho J&T Express. Chạy: python main.py"""
from doi_chieu_lo import second_brute, second_fast, second_new, parse_weights, parse_number, compare

MAX_SIZE = 6


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== J&T EXPRESS - ĐỐI CHIẾU LỜI GIẢI =====")
    print("1. Chạy thử một lô")
    print("2. Đối chiếu bản nhanh với bản vét cạn")
    print("3. Đối chiếu bản viết lại với bản vét cạn")
    print("4. Đổi khối lượng lớn nhất khi sinh lô")
    print("5. Thoát")


def show_compare(name, func, max_value):
    """Có sẵn. Hỏi hạt giống và số lô, chạy compare, in kết quả."""
    seed = parse_number(input("Hạt giống: "), 0, 9999, "Hạt giống")
    rounds = parse_number(input("Số lô: "), 1, 5000, "Số lô")
    wrong, index, case = compare(func, second_brute, seed, rounds, MAX_SIZE, max_value)
    head = "Hạt giống %d, %d lô, khối lượng 1 đến %d" % (seed, rounds, max_value)
    if wrong == 0:
        print("%s: %s khớp cả %d lô" % (head, name, rounds))
    else:
        print("%s: %s sai %d lô, lô sai đầu tiên là lô %d: %s" % (head, name, wrong, index, case))


def main():
    """Vòng lặp menu: đọc lựa chọn 1-5; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    max_value = 3

    while True:
        show_menu()
        choice = input("Chọn chức năng: ").strip()

        try:
            if choice == "1":
                text = input("Nhập khối lượng các kiện (kg), cách nhau bằng dấu cách: ")
                weights = parse_weights(text)

                brute = second_brute(weights.copy())
                fast = second_fast(weights.copy())
                new = second_new(weights.copy())

                print(
                    "Lô %s: vét cạn %s | bản nhanh %s | bản viết lại %s"
                    % (weights, brute, fast, new)
                )

            elif choice == "2":
                show_compare("Bản nhanh", second_fast, max_value)

            elif choice == "3":
                show_compare("Bản viết lại", second_new, max_value)

            elif choice == "4":
                max_value = parse_number(
                    input("Khối lượng lớn nhất (1-1000): "),
                    1,
                    1000,
                    "Khối lượng lớn nhất"
                )
                print("Đã đổi khối lượng lớn nhất thành %d kg" % max_value)

            elif choice == "5":
                print("Tạm biệt!")
                break

            else:
                print("Lỗi: Vui lòng chọn chức năng từ 1 đến 5")

        except ValueError as error:
            print("Lỗi: %s" % error)


if __name__ == "__main__":
    main()
