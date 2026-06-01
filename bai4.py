order_list = []
while True:
    print('===== HỆ THỐNG QUẢN LÝ ĐƠN HÀNG GRAB EXPRESS =====');
    print('1. Hiển thị danh sách đơn hàng')
    print('2. Cập nhật đơn hàng')
    print('3. Thống kê đơn hàng theo trạng thái')
    print('4. Thoát chương trình')
    user_choice = input('Nhập lựa chọn của bạn (1-4):').strip()
    match user_choice:
        case '1':
            if (len(order_list) == 0):
                print('Danh sách đơn hàng hiện đang trống.')
            else:
                print('Danh sách đơn hàng hiện tại:')
                for i, order in enumerate(order_list):
                    print(f'{i + 1}. {order}')
                
        case '2':
            while True:
                print('\n----- CẬP NHẬT DANH SÁCH ĐƠN HÀNG -----')
                print('1. Thêm đơn hàng mới')
                print('2. Sửa đơn hàng theo vị trí')
                print('3. Xóa đơn hàng theo vị trí')
                print('4. Quay lại menu chính')
                choice = input('Chọn chức năng (1-4): ').strip()
                match choice:
                    case '1':
                        code = input('Nhập mã đơn hàng: ').strip().upper()
                        status = input('Nhập trạng thái: ').strip().upper()

                        order = f"{code} - {status}"
                        order_list.append(order)

                        print('Đã thêm đơn hàng!')
                    case '2':
                        pos = input('Nhập vị trí cần sửa: ').strip()

                        if not pos.isdigit():
                            print('Vị trí không hợp lệ!')
                            continue

                        pos = int(pos)

                        if pos < 1 or pos > len(order_list):
                            print('Không tồn tại đơn hàng ở vị trí này!')
                        else:
                            code = input('Nhập mã mới: ').strip().upper()
                            status = input('Nhập trạng thái mới: ').strip().upper()

                            order_list[pos - 1] = f"{code} - {status}"
                            print('Đã cập nhật đơn hàng!')
                    case '3':
                        pos = input('Nhập vị trí cần xóa: ').strip()

                        if not pos.isdigit():
                            print('Vị trí không hợp lệ!')
                            continue

                        pos = int(pos)

                        if pos < 1 or pos > len(order_list):
                            print('Không tồn tại đơn hàng ở vị trí này!')
                        else:
                            removed = order_list.pop(pos - 1)
                            print(f'Đã xóa: {removed}')
                    case '4':
                        print('Quay lại menu chính')
                        break
                    case _:
                        print('Lựa chọn không hợp lệ!')
        case '3':
            pending = 0
            delivering = 0
            completed = 0
            cancelled = 0

            for order in order_list:
                parts = order.split(' - ')
                if len(parts) == 2:
                    status = parts[1]

                    if status == 'PENDING':
                        pending += 1
                    elif status == 'DELIVERING':
                        delivering += 1
                    elif status == 'COMPLETED':
                        completed += 1
                    elif status == 'CANCELLED':
                        cancelled += 1

            print('\n===== THỐNG KÊ ĐƠN HÀNG =====')
            print(f'PENDING: {pending}')
            print(f'DELIVERING: {delivering}')
            print(f'COMPLETED: {completed}')
            print(f'CANCELLED: {cancelled}')
            print(f'Tổng số đơn hàng: {len(order_list)}')
        case '4':
            print('Thoát chương trình')
            break
        case _:
            print('Lựa chọn không hợp lệ!')    