import logging

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s",
    datefmt="%Y-%m-%d %H:%M:%S",
)


energy_db = [
    {
        "id": "M01",
        "location": "Mechanical Shop A",
        "old_index": 1200,
        "new_index": 4500,
        "status": "Normal",
    },
    {
        "id": "M02",
        "location": "Assembly Line B",
        "old_index": 2300,
        "new_index": 8500,
        "status": "Overload",
    },
]


def get_valid_integer(prompt_msg: str):
    while True:
        try:
            value = int(input(prompt_msg))

            if value < 0:
                print("Lỗi: Dữ liệu phải lớn hơn 0. Vui lòng cập nhập lại")
                continue
            return value
        except ValueError:
            print("Lỗi vui lòng nhập lại")


def find_device(device_id: str, devices: list):
    return next((device for device in devices if device_id == device["id"]), None)


def display_devices(devices: list):
    print("\n=== DANH SÁCH THIẾT BỊ ===")
    if not devices:
        print("Lỗi danh sách hiện đang trống")
        return

    print(
        f"{'MÃ TB':<6} | {'VỊ TRÍ PHÂN XƯỞNG':<25} | {'CHỈ SỐ CŨ':<10} | {'CHỈ SỐ MỚI':<10} | {'TRẠNG THÁI'}"
    )
    print("-" * 75)
    for d in devices:
        print(
            f"{d['id']:<6} | {d['location']:<25} | {d['old_index']:<10} | {d['new_index']:<10} | {d['status']}"
        )
    print("-" * 75)


def update_index(devices: list):
    print("\n=== CẬP NHẬP CHỈ SỐ ĐIỆN ===")
    device_id = input("Nhập mã thiết bị: ").strip().upper()

    device = find_device(device_id, devices)

    if not device:
        print(
            f"[Lỗi] (ERR-E01): Mã thiết bị {device_id} không tồn tại trong danh sách hệ thống"
        )
        return

    old_idx = get_valid_integer("Nhập chỉ số cũ: ")

    while True:
        new_idx = get_valid_integer("Nhập chỉ số mới: ")
        if new_idx < old_idx:
            print(
                f"[Lỗi] (ERR-E02): Chỉ số mới ({new_idx}) không được nhỏ hơn chỉ số cũ ({old_idx}). Vui lòng nhập lại!"
            )
        else:
            break

    device["old_index"] = old_idx
    device["new_index"] = new_idx
    print(f"[Thành công]: Thiết bị {device_id} đã được cập nhật số liệu mới")


def activate_warning(devices: list):
    print("\n--- KÍCH HOẠT TRẠNG THÁI CẢNH BÁO ---")
    device_id = input("Nhập mã thiết bị cần duyệt: ").strip().upper()

    device = find_device(device_id, devices)

    if not device:
        print(
            f"[Lỗi] (ERR-E01): Mã thiết bị {device_id} không tồn tại trong danh sách hệ thống"
        )
        return

    consumed = device["new_index"] - device["old_index"]
    print(
        f"Tìm thấy thiết bị tại: {device['location']} (Lượng tiêu thụ: {consumed:,} kWh)"
    )

    if device["status"] == "Overload":
        print(
            f"[Lỗi] (ERR-E04): Thao tác bị hủy! Thiết bị {device_id} đã được kích hoạt trạng thái OVERLOAD từ trước!"
        )
        return

    if consumed > 5000:
        device["status"] = "Overload"
        logging.warning(
            f"[Cảnh báo]: Thiết bị {device_id} đã vượt ngưỡng tiêu thụ an toàn, chuyển sang OVERLOAD!"
        )
        print(
            f"[Thành công]: Thiết bị {device_id} đã được kích hoạt trạng thái OVERLOAD!"
        )
    else:
        print(f"[Thông báo]: Thiết bị {device_id} vẫn trong ngưỡng an toàn.")


def calculate_financials(devices: list):

    total_kwh = sum(d["new_index"] - d["old_index"] for d in devices)
    base_cost = total_kwh * 3000

    discount_rate = 0.03 if total_kwh >= 50000 else 0.0
    discount_amount = base_cost * discount_rate
    final_cost = base_cost - discount_amount

    return total_kwh, base_cost, discount_amount, final_cost


def display_financial_report(devices: list):
    print("\n--- TỔNG LƯỢNG ĐIỆN & CHI PHÍ NĂNG LƯỢNG ---")

    total_kwh, base_cost, discount_amount, final_cost = calculate_financials(devices)

    print(f"Tổng lượng điện tiêu thụ: {total_kwh:,} kWh")
    print(f"Chi phí cơ sở: {base_cost:,.0f} VND")
    if discount_amount > 0:
        print(f"Chiết khấu (3%): -{discount_amount:,.0f} VND")
    print(f"Tổng tiền thanh toán: {final_cost:,.0f} VND")


def main():
    while True:
        print("\n" + "=" * 45)
        print("    SMART ENERGY MONITOR - PHÒNG CƠ ĐIỆN")
        print("=" * 45)
        print("1. Xem danh sách thiết bị giám sát")
        print("2. Cập nhật chỉ số điện tiêu thụ (Check-in)")
        print("3. Kích hoạt trạng thái cảnh báo quá tải")
        print("4. Tính tổng lượng điện & Chi phí năng lượng")
        print("5. Thoát chương trình")
        print("=" * 45)

        choice = input("Mời chọn chức năng (1-5): ").strip()

        if choice == "1":
            display_devices(energy_db)
        elif choice == "2":
            update_index(energy_db)
        elif choice == "3":
            activate_warning(energy_db)
        elif choice == "4":
            display_financial_report(energy_db)
        elif choice == "5":
            print("Cảm ơn bạn đã sử dụng hệ thống Smart Energy Monitor. Tạm biệt!")
            break
        else:
            print("[Lỗi]: Lựa chọn không hợp lệ. Vui lòng chọn từ 1 đến 5.")


if __name__ == "__main__":
    main()
