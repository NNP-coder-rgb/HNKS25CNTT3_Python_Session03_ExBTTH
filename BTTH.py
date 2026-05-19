confirm = ""
while confirm != 'n':
    count_employee = int(input('Nhập vào số lượng nhân viên cần quản lý(count_employee > 0):'))
    while count_employee <= 0:
        print('[LỖi] Hãy nhập số lượng nhân viên lớn hơn 0')
        count_employee = int(input('Nhập vào số lượng nhân viên cần quản lý(count_employee > 0):'))

    for i in range(1, count_employee+1):
        print(f'Nhân viên {i}')
        full_name = input('Tên nhân viên: ')
        count_day = int(input('Số ngày đi làm\n'))
        
        print('Thông tin nhân viên: ')
        print(f'Tên: {full_name}')
        print(f'Số ngày đi làm: {count_day}')
        if count_day >= 20:
            print('Nhân viên chuyên cần tốt\n\n')
        elif count_day < 20:
            print('Cần cải thiện chuyên cần\n\n')

    confirm = input('Tiếp tục chương trình? (y/n): ')
    if confirm == 'n':
        print('Chương trình kết thúc')
    else:
        print('Bạn chỉ được nhập (y/n)!')