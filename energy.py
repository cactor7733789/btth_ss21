import logging
BASE_PRICE = 3000
OVERLOAD_THRESHOLD = 5000
DISCOUNT_THRESHOLD = 50000
DISCOUNT_PERCENT = 3
def show_devices(devices):
    if not devices:
        print("Hệ thống chưa có thiết bị nào.")
        return

    print(f"{'ID':<10}{'Location':<25}{'Old Index':<15}{'New Index':<15}{'Status':<10}")
    print("-" * 75)

    for device in devices:
        print(
            f"{device['id']:<10}"
            f"{device['location']:<25}"
            f"{device['old_index']:<15}"
            f"{device['new_index']:<15}"
            f"{device['status']:<10}"
        )


def find_device_by_id(devices, device_id):
    for device in devices:
        if device["id"] == device_id:
            return device
    return None


def input_non_negative_number(message):
    while True:
        try:
            value = int(input(message))
            if value < 0:
                print("Giá trị phải lớn hơn hoặc bằng 0.")
            else:
                return value
        except ValueError:
            print("Vui lòng nhập số hợp lệ.")


def update_indices(devices):
    device_id = input("Nhập mã thiết bị: ").strip()
    device = find_device_by_id(devices, device_id)

    if device is None:
        print("ERR-E01: Không tìm thấy mã thiết bị.")
        return

    old_index = input_non_negative_number("Nhập chỉ số cũ: ")

    while True:
        new_index = input_non_negative_number("Nhập chỉ số mới: ")
        if new_index < old_index:
            print("ERR-E02: Chỉ số mới không được nhỏ hơn chỉ số cũ.")
        else:
            break

    device["old_index"] = old_index
    device["new_index"] = new_index

    logging.info(f"Đã cập nhật chỉ số cho thiết bị {device_id}.")
    print("Cập nhật chỉ số thành công.")


def activate_alert(devices):
    device_id = input("Nhập mã thiết bị cần kiểm tra: ").strip()
    device = find_device_by_id(devices, device_id)

    if device is None:
        print("ERR-E01: Không tìm thấy mã thiết bị.")
        return

    if device["status"] == "Overload":
        print("ERR-E04: Thiết bị đã ở trạng thái Overload.")
        return

    consumption = device["new_index"] - device["old_index"]

    if consumption > OVERLOAD_THRESHOLD:
        device["status"] = "Overload"
        logging.warning(f"Thiết bị {device_id} đã bị quá tải.")
        print("Kích hoạt cảnh báo quá tải thành công.")
    else:
        print("Thiết bị chưa vượt ngưỡng quá tải.")


def calculate_energy_financials(devices):
    total_energy = 0

    for device in devices:
        total_energy += device["new_index"] - device["old_index"]

    total_cost = total_energy * BASE_PRICE

    if total_energy >= DISCOUNT_THRESHOLD:
        discount_percent = DISCOUNT_PERCENT
    else:
        discount_percent = 0

    final_cost = total_cost * (1 - discount_percent / 100)

    return total_energy, discount_percent, final_cost


def main():
    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s - %(levelname)s - %(message)s"
    )

    devices = [
        {
            "id": "M01",
            "location": "Mechanical Shop A",
            "old_index": 1200,
            "new_index": 4500,
            "status": "Normal"
        },
        {
            "id": "M02",
            "location": "Assembly Line B",
            "old_index": 2300,
            "new_index": 8500,
            "status": "Overload"
        }
    ]

    while True:
        print("\n===== SMART ENERGY MONITOR =====")
        print("1. Xem danh sách thiết bị")
        print("2. Cập nhật chỉ số điện")
        print("3. Kích hoạt cảnh báo quá tải")
        print("4. Tính tổng điện và chi phí")
        print("5. Thoát chương trình")

        try:
            choice = int(input("Nhập lựa chọn: "))
        except ValueError:
            print("Vui lòng nhập số từ 1 đến 5.")
            continue

        if choice == 1:
            show_devices(devices)
        elif choice == 2:
            update_indices(devices)
        elif choice == 3:
            activate_alert(devices)
        elif choice == 4:
            total_energy, discount_percent, final_cost = calculate_energy_financials(devices)

            print(f"Tổng lượng điện tiêu thụ: {total_energy} kWh")
            print(f"Chiết khấu áp dụng: {discount_percent}%")
            print(f"Tổng tiền sau chiết khấu: {final_cost:,.0f} VND")
        elif choice == 5:
            print("Tạm biệt! Chương trình kết thúc.")
            break
        else:
            print("Lựa chọn không hợp lệ. Vui lòng nhập từ 1 đến 5.")


if __name__ == "__main__":
    main()