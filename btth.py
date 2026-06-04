blood_inventory = [
    "BL001-Nguyen Van A-O+-250-31/12/2026",
    "BL002-Tran Thi B-A--350-15/11/2026",
    "BL003-Le Van C-AB+-250-20/10/2026"
]

def display_inventory(inventory):
    print('--- DANH SÁCH KHO MÁU ---')
    total = 0
    for info in inventory:
        if '--' in info:
            first_half, second_half = info.split('--', 1)
            
            part_first = first_half.split('-')
            part_second = second_half.split('-')
            
            blood_id = part_first[0]
            name = part_first[1]
            type_blood = part_first[2] + '-'
            quantity = int(part_second[0])
            date = part_second[1]
        else:
            part = info.split('-')
            blood_id = part[0]
            name = part[1]
            type_blood = part[2]
            quantity = int(part[3])
            date = part[4]
            
        print(f'Mã Túi: {blood_id} | Người hiến: {name} | Nhóm máu: {type_blood} | Thể tích: {quantity} | Ngày hết hạn {date}')
        total += quantity
    print(f'Tổng thể tích máu trong kho: {total}')
    
def add_blood_bag(inventory):
    print('--- NHẬP TÚI MÁU MỚI ---')

    bag_id = input('Nhập mã túi máu mới: ').strip().upper()
    if not bag_id:
        print('\nLỗi: Mã túi máu không được để trống!')
        return

    for item in inventory:
        existing_id = item.split('-')[0].upper()
        if bag_id == existing_id:
            print(f'\nLỗi: Mã túi máu {bag_id} đã tồn tại! Vui lòng nhập mã khác.')
            return

    donor_raw = input('Nhập tên người hiến: ').strip()
    if not donor_raw:
        print('Lỗi: Tên người hiến không được để trống!')
        return
    donor = donor_raw.title()

    blood_type = input('Nhập nhóm máu: ').strip().upper()

    volume_input = input('Nhập thể tích (ml): ').strip()
    if not volume_input.isdigit():
        print('Lỗi: Thể tích phải là số nguyên lớn hơn 0!')
        return
    
    volume = int(volume_input)
    if volume <= 0:
        print('Lỗi: Thể tích phải là số nguyên lớn hơn 0!')
        return

    expiry = input('Nhập ngày hết hạn (DD/MM/YYYY): ').strip()

    new_bag = '-'.join([bag_id, donor, blood_type, str(volume), expiry])
    inventory.append(new_bag)
    
    print(f'Thành công: Đã nhập túi máu {bag_id} vào kho!')
    print(f'Sau khi chuẩn hóa, dữ liệu được lưu vào list là:\n{new_bag}')

def update_expiry(inventory):
    print('--- GIA HẠN / SỬA NGÀY HẾT HẠN ---')
    bag_id_input = input('Nhập mã túi máu cần cập nhật: ').strip().upper()
    
    if not bag_id_input:
        print('Lỗi: Mã túi máu không được để trống!')
        return

    found = False
    for i in range(len(inventory)):
        parts = inventory[i].split('-')
        if parts[0].upper() == bag_id_input:
            new_expiry = input('Nhập ngày hết hạn mới: ').strip()

            parts[4] = new_expiry
            inventory[i] = '-'.join(parts)

            print(f'Thành công: Đã cập nhật ngày hết hạn cho túi máu {parts[0]}!')
            found = True
            break
            
    if not found:
        print(f'Lỗi: Không tìm thấy túi máu {bag_id_input} trong kho!')

def remove_blood_bag(inventory):
    print('--- XUẤT / HỦY TÚI MÁU ---')
    bag_id_input = input('Nhập mã túi máu cần xuất/hủy: ').strip().upper()

    found_index = -1
    for i in range(len(inventory)):
        if inventory[i].split('-')[0].upper() == bag_id_input:
            found_index = i
            break

    if found_index != -1:
        removed_bag = inventory.pop(found_index)
        actual_id = removed_bag.split('-')[0]
        print(f'Thành công: Đã xuất túi máu {actual_id} khỏi kho!')
    else:
        print(f'Lỗi: Không tìm thấy túi máu {bag_id_input} trong kho!')

while True:
    print('=== HỆ THỐNG QUẢN LÝ KHO MÁU RIKKEI ===')
    print('1. Xem danh sách túi máu trong kho\n2. Nhập túi máu mới\n3. Gia hạn / Sửa ngày hết hạn\n4. Xuất / Hủy túi máu\n5. Thoát chương trình ')
    print('=======================================')
    
    choice = input('Chọn chức năng (1-5): ')
    match choice:
        case '1':
            display_inventory(blood_inventory)
        case '2':
            add_blood_bag(blood_inventory)
        case '3':
            update_expiry(blood_inventory)
        case '4':
            remove_blood_bag(blood_inventory)
        case '5':
            print('chương trình kết thúc')
            break
        case _:
            print('Vui lòng nhập lại!')