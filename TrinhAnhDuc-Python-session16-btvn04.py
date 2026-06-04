patient_records = [
    "BN001-Nguyen Van A-1985-Viem Phoi",
    "BN002-Tran Thi B-1990-Sot Xuat Huyet",
    "BN003-Le Van C-2015-Viem Phe Quan"
]

CURRENT_YEAR = 2025


def find_patient_index(records, patient_id):
    patient_id = patient_id.strip().upper()

    for i in range(len(records)):
        if records[i].startswith(patient_id + "-"):
            return i

    return -1


def display_records(records):
    print("\n--- DANH SÁCH BỆNH NHÂN ---")

    if len(records) == 0:
        print("Hệ thống hiện chưa có hồ sơ nào.")
        return

    for i in range(len(records)):
        data = records[i].split("-")

        print(
            f"{i + 1}. [{data[0]}] {data[1]:<20} | "
            f"Năm sinh: {data[2]} | "
            f"Chẩn đoán: {data[3]}"
        )


def add_patient(records):
    print("\n--- THÊM HỒ SƠ BỆNH NHÂN MỚI ---")

    patient_id = input("Nhập mã bệnh nhân: ").strip().upper()

    if patient_id == "":
        print("Mã bệnh nhân không được để trống!")
        return

    if find_patient_index(records, patient_id) != -1:
        print("Mã bệnh nhân đã tồn tại!")
        return

    name = input("Nhập tên bệnh nhân: ").strip()

    if name == "":
        print("Tên bệnh nhân không được để trống!")
        return

    name = name.replace("-", " ").title()

    while True:
        birth_year = input("Nhập năm sinh: ").strip()

        if birth_year.isdigit():
            birth_year = int(birth_year)

            if 1900 <= birth_year <= CURRENT_YEAR:
                break

        print("Năm sinh không hợp lệ, vui lòng nhập lại!")

    diagnosis = input("Nhập chẩn đoán: ").strip()

    if diagnosis == "":
        print("Chẩn đoán không được để trống!")
        return

    diagnosis = diagnosis.replace("-", " ").capitalize()

    new_record = (
        patient_id
        + "-"
        + name
        + "-"
        + str(birth_year)
        + "-"
        + diagnosis
    )

    records.append(new_record)

    print("\nThêm hồ sơ bệnh nhân thành công!")
    print("Dữ liệu được lưu:")
    print(new_record)


def update_diagnosis(records):
    print("\n--- CẬP NHẬT CHẨN ĐOÁN THEO MÃ BN ---")

    patient_id = input("Nhập mã bệnh nhân cần cập nhật: ").strip().upper()

    index = find_patient_index(records, patient_id)

    if index == -1:
        print(f"Không tìm thấy bệnh nhân mang mã {patient_id}!")
        return

    data = records[index].split("-")

    print(f"\nTìm thấy bệnh nhân: {data[1]}")
    print(f"Chẩn đoán hiện tại: {data[3]}")

    new_diagnosis = input("Nhập chẩn đoán mới: ").strip()

    if new_diagnosis == "":
        print("Chẩn đoán không được để trống!")
        return

    new_diagnosis = new_diagnosis.replace("-", " ").capitalize()

    data[3] = new_diagnosis

    records[index] = "-".join(data)

    print("\nCập nhật chẩn đoán thành công!")


def generate_age_report(records):
    children = 0
    adults = 0
    elderly = 0

    for record in records:
        data = record.split("-")

        birth_year = int(data[2])
        age = CURRENT_YEAR - birth_year

        if age < 16:
            children += 1
        elif age <= 60:
            adults += 1
        else:
            elderly += 1

    print("\n--- BÁO CÁO PHÂN LOẠI ĐỘ TUỔI ---")
    print(f"Trẻ em (<16 tuổi): {children}")
    print(f"Trưởng thành (16-60 tuổi): {adults}")
    print(f"Người cao tuổi (>60 tuổi): {elderly}")


def main():
    while True:
        print("\n===== HỆ THỐNG QUẢN LÝ BỆNH ÁN RIKKEI HOSPITAL =====")
        print("1. Xem danh sách hồ sơ bệnh án")
        print("2. Thêm hồ sơ bệnh nhân mới")
        print("3. Cập nhật chẩn đoán theo Mã BN")
        print("4. Báo cáo phân loại theo độ tuổi")
        print("5. Thoát chương trình")
        print("===================================================")

        choice = input("Chọn chức năng (1-5): ")

        match choice:
            case "1":
                display_records(patient_records)

            case "2":
                add_patient(patient_records)

            case "3":
                update_diagnosis(patient_records)

            case "4":
                generate_age_report(patient_records)

            case "5":
                print("Cảm ơn bác sĩ đã sử dụng hệ thống!")
                break

            case _:
                print("Lựa chọn không hợp lệ, vui lòng nhập từ 1 đến 5!")


main()