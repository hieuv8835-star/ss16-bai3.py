patients = [
    ["BN001", "Nguyen Van A", "Nam", "Viem Phoi"],
    ["BN002", "Tran Thi B", "Nu", "Sot Xuat Huyet"]
]

def validate_gender(gender_input):
    gender = gender_input.strip().lower()
    return gender in ["nam", "nu"]

def find_patient_index(patient_list, patient_id):
    patient_id = patient_id.strip().upper()
    for i, patient in enumerate(patient_list):
        if patient[0].strip().upper() == patient_id:
            return i
    return -1

def display_patients(patient_list):
    print("----- DANH SÁCH BỆNH NHÂN ĐANG ĐIỀU TRỊ -----")

    if len(patient_list) == 0:
        print("Hiện không có bệnh nhân nào đang điều trị.")
        return

    for i, p in enumerate(patient_list, 1):
        print(f"{i}. Mã: {p[0]} | Tên: {p[1]} | Giới tính: {p[2]} | Bệnh: {p[3]}")

def add_patient(patient_list):
    print("----- TIẾP NHẬN BỆNH NHÂN MỚI -----")

    patient_id = input("Nhập mã bệnh nhân: ").strip()
    if patient_id == "":
        print("Mã bệnh nhân không được để trống!")
        return

    patient_id = patient_id.upper()

    if find_patient_index(patient_list, patient_id) != -1:
        print("Mã bệnh nhân đã tồn tại trong hệ thống, vui lòng kiểm tra lại!")
        return

    name = input("Nhập tên bệnh nhân: ").strip()
    if name == "":
        print("Tên bệnh nhân không được để trống!")
        return
    name = name.title()

    gender = input("Nhập giới tính Nam/Nu: ")
    while not validate_gender(gender):
        print("Giới tính không hợp lệ, vui lòng nhập lại!")
        gender = input("Nhập giới tính Nam/Nu: ")

    gender = gender.strip().capitalize()

    disease = input("Nhập chẩn đoán bệnh: ").strip()
    disease = disease.capitalize()

    patient_list.append([patient_id, name, gender, disease])
    print("Tiếp nhận bệnh nhân thành công!")

def update_diagnosis(patient_list):
    print("----- CẬP NHẬT CHẨN ĐOÁN BỆNH -----")

    patient_id = input("Nhập mã bệnh nhân cần cập nhật: ").strip()
    if patient_id == "":
        print("Mã bệnh nhân không được để trống!")
        return

    idx = find_patient_index(patient_list, patient_id)

    if idx == -1:
        print(f"Không tìm thấy hồ sơ mang mã {patient_id.upper()}!")
        return

    print("Tìm thấy bệnh nhân:", patient_list[idx][1])
    print("Chẩn đoán hiện tại:", patient_list[idx][3])

    new_disease = input("Nhập chẩn đoán mới: ").strip()
    if new_disease == "":
        print("Chẩn đoán bệnh không được để trống!")
        return

    patient_list[idx][3] = new_disease.capitalize()
    print("Cập nhật chẩn đoán bệnh thành công!")

def search_by_disease(patient_list):
    print("----- TÌM KIẾM BỆNH NHÂN THEO TÊN BỆNH -----")

    keyword = input("Nhập từ khóa tên bệnh: ").strip()
    if keyword == "":
        print("Từ khóa tìm kiếm không được để trống!")
        return

    keyword_lower = keyword.lower()

    results = []
    count = 0

    for p in patient_list:
        if keyword_lower in p[3].lower():
            results.append(p)
            count += 1

    if len(results) == 0:
        print("Không tìm thấy bệnh nhân nào phù hợp.")
    else:
        print("Kết quả tìm kiếm:")
        for i, p in enumerate(results, 1):
            print(f"{i}. Mã: {p[0]} | Tên: {p[1]} | Giới tính: {p[2]} | Bệnh: {p[3]}")

    print(f"\nCó tổng cộng {count} bệnh nhân mắc bệnh liên quan đến '{keyword}'.")

def main():
    while True:
        print("\n===== HỆ THỐNG QUẢN LÝ BỆNH NHÂN RIKKEI =====")
        print("1. Hiển thị danh sách bệnh nhân")
        print("2. Tiếp nhận bệnh nhân mới")
        print("3. Cập nhật chẩn đoán bệnh theo mã BN")
        print("4. Tìm kiếm và thống kê theo tên bệnh")
        print("5. Thoát chương trình")
        print("===========================================")

        choice = input("Nhập lựa chọn của bạn: ").strip()

        if not choice.isdigit():
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1-5!")
            continue

        choice = int(choice)

        if choice == 1:
            display_patients(patients)
        elif choice == 2:
            add_patient(patients)
        elif choice == 3:
            update_diagnosis(patients)
        elif choice == 4:
            search_by_disease(patients)
        elif choice == 5:
            print("Cảm ơn bác sĩ đã sử dụng hệ thống!")
            break
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1-5!")

main()