# Nhập số lượng phòng
room_count = int(input("Nhập số lượng phòng học: "))

# Bẫy 1
if room_count <= 0:
    print("Số lượng phòng học không hợp lệ")
else:
    # Duyệt từng phòng
    for room in range(1, room_count + 1):
        print(f"\n--- Phòng {room} ---")
        
        # Nhập dữ liệu phòng
        rows = int(input("Nhập số hàng ghế: "))
        seats = int(input("Nhập số ghế mỗi hàng: "))
        
        # Bẫy 3: phòng quá lớn
        if rows > 10 or seats > 10:
            print("Phòng quá lớn. Dừng nhập dữ liệu")
            break
        
        # Bẫy 2: dữ liệu không hợp lệ
        if rows <= 0 or seats <= 0:
            print("Dữ liệu phòng học không hợp lệ. Bỏ qua phòng này")
            continue
        
        # In sơ đồ chỗ ngồi
        print("Sơ đồ chỗ ngồi:")
        
        # Nested loop
        for i in range(rows):
            for j in range(seats):
                print("*", end="")
            print()  # xuống dòng