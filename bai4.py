import datetime

patient_records = [
    "BN001-Nguyen Van A-1985-Viem Phoi",
    "BN002-Tran Thi B-1990-Sot Xuat Huyet",
    "BN003-Le Van C-2015-Viem Phe Quan"
]
def find_patient_index(records, patient_id):
    """
    Tìm kiếm vị trí index của bệnh nhân dựa vào Mã BN trong chuỗi.
    Trả về index nếu tìm thấy, ngược lại trả về -1.
    """
    cleaned_id = patient_id.strip().upper()
    for index, record in enumerate(records):
        # Dùng .startswith() kèm dấu gạch ngang để đảm bảo khớp chính xác mã
        if record.startswith(cleaned_id + "-"):
            return index
    return -1
def display_records(records):
    """Chức năng 1: Xem danh sách hồ sơ bệnh án dưới dạng bảng căn lề"""
    print("\n--- DANH SÁCH BỆNH NHÂN --------------------------------------------------")
    if not records:
        print("Hệ thống hiện chưa có hồ sơ nào.")
        print("--------------------------------------------------------------------------")
        return
        
    for i, record in enumerate(records, start=1):
        # Tách chuỗi lưu trữ thành các trường dữ liệu riêng biệt
        parts = record.split("-")
        ma_bn = parts[0]
        ten_bn = parts[1]
        nam_sinh = parts[2]
        chan_doan = parts[3]
        
        # In căn lề theo định dạng yêu cầu của terminal
        print(f"{i}. [{ma_bn}] {ten_bn:<18} | Năm sinh: {nam_sinh} | Chẩn đoán: {chan_doan}")
    print("--------------------------------------------------------------------------")


def add_patient(records):
    """Chức năng 2: Thêm hồ sơ bệnh nhân mới và thực hiện chuẩn hóa dữ liệu"""
    print("\n--- THÊM HỒ SƠ BỆNH NHÂN MỚI ---")
    
    # Nhập và xử lý Mã BN (Bẫy trùng mã)
    raw_id = input("Nhập mã bệnh nhân: ").strip().upper()
    if not raw_id:
        print("Mã bệnh nhân không được để trống!")
        return
    if find_patient_index(records, raw_id) != -1:
        print("Mã bệnh nhân đã tồn tại!")
        return
        
    # Nhập và xử lý Tên BN (Xử lý bẫy ký tự '-')
    raw_name = input("Nhập tên bệnh nhân: ")
    cleaned_name = raw_name.replace("-", " ").strip().title()
    if not cleaned_name:
        print("Tên bệnh nhân không được để trống!")
        return
        
    # Nhập và xử lý Năm sinh (Vòng lặp xử lý bẫy nhập sai định dạng / sai khoảng năm)
    current_year = datetime.datetime.now().year  # Năm hiện tại hệ thống (2026)
    while True:
        raw_year = input("Nhập năm sinh: ").strip()
        if raw_year.isdigit():
            year_int = int(raw_year)
            if 1900 <= year_int <= current_year:
                break
        print("Năm sinh không hợp lệ, vui lòng nhập lại!")
        
    # Nhập và xử lý Chẩn đoán (Xử lý bẫy ký tự '-')
    raw_diagnosis = input("Nhập chẩn đoán: ")
    cleaned_diagnosis = raw_diagnosis.replace("-", " ").strip().capitalize()
    if not cleaned_diagnosis:
        print("Chẩn đoán không được để trống!")
        return
        
    # Ghép dữ liệu thành chuỗi format chuẩn hóa và đưa vào danh sách
    new_record = f"{raw_id}-{cleaned_name}-{raw_year}-{cleaned_diagnosis}"
    records.append(new_record)
    print("\nThêm hồ sơ bệnh nhân thành công!")


def update_diagnosis(records):
    """Chức năng 3: Cập nhật chẩn đoán mới cho bệnh nhân (Cơ chế String biến đổi)"""
    print("\n--- CẬP NHẬT CHẨN ĐOÁN THEO MÃ BN ---")
    raw_id = input("Nhập mã bệnh nhân cần cập nhật: ")
    
    index = find_patient_index(records, raw_id)
    if index == -1:
        print(f"Không tìm thấy bệnh nhân mang mã {raw_id.strip().upper()}!")
        return
        
    # Tách chuỗi cũ ra thành List các thành phần để thao tác
    parts = records[index].split("-")
    print(f"\nTÌm thấy bệnh nhân: {parts[1]}")
    print(f"Chẩn đoán hiện tại: {parts[3]}")
    
    raw_new_diagnosis = input("Nhập chẩn đoán mới: ")
    cleaned_new_diagnosis = raw_new_diagnosis.replace("-", " ").strip().capitalize()
    if not cleaned_new_diagnosis:
        print("Chẩn đoán mới không được để trống!")
        return
        
    # Cập nhật phần tử cuối cùng trong list tạm thời
    parts[3] = cleaned_new_diagnosis
    
    # Ghép lại thành chuỗi mới hoàn chỉnh và gán đè lại vào danh sách gốc
    records[index] = "-".join(parts)
    print("\nCập nhật chẩn đoán thành công!")


def generate_age_report(records):
    """Chức năng 4: Báo cáo phân loại bệnh nhân theo nhóm độ tuổi"""
    print("\n--- BÁO CÁO PHÂN LOẠI THEO ĐỘ TUỔI ---")
    
    count_children = 0      # Dưới 16 tuổi
    count_adults = 0        # Từ 16 đến 60 tuổi
    count_elderly = 0       # Trên 60 tuổi
    
    current_year = datetime.datetime.now().year  # Lấy năm hiện hành (2026)
    
    for record in records:
        parts = record.split("-")
        birth_year = int(parts[2])
        age = current_year - birth_year
        
        # Phân loại độ tuổi
        if age < 16:
            count_children += 1
        elif 16 <= age <= 60:
            count_adults += 1
        else:
            count_elderly += 1
            
    print(f"Trẻ em: {count_children} bệnh nhân")
    print(f"Trưởng thành: {count_adults} bệnh nhân")
    print(f"Người cao tuổi: {count_elderly} bệnh nhân")
    print("--------------------------------------")

def main():
    while True:
        print("\n===== HỆ THỐNG QUẢN LÝ BỆNH ÁN RIKKEI HOSPITAL =====")
        print("1. Xem danh sách hồ sơ bệnh án")
        print("2. Thêm hồ sơ bệnh nhân mới")
        print("3. Cập nhật chẩn đoán theo Mã BN")
        print("4. Báo cáo phân loại theo độ tuổi")
        print("5. Thoát chương trình")
        print("==================================================")
        
        choice = input("Chọn chức năng (1-5): ").strip()
        
        if choice == "1":
            display_records(patient_records)
        elif choice == "2":
            add_patient(patient_records)
        elif choice == "3":
            update_diagnosis(patient_records)
        elif choice == "4":
            generate_age_report(patient_records)
        elif choice == "5":
            print("\nCảm ơn bác sĩ đã sử dụng hệ thống!")
            break
        else:
            print("\nLựa chọn không hợp lệ, vui lòng nhập số từ 1-5!")


if __name__ == "__main__":
    main()