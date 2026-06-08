players = [{"player_id":'CT001',"Player_Name":"Ronaldo","Match":10,"Goal":5,"assit":4,"classify":20 ,"form":"Dự bị chiến lược"}]

def validate_number(text):
    while True: 
        try:
            value = int(input(text))
            if(value < 0): 
                print("Lỗi!!!")
                continue
            return value
        except ValueError: 
            print("Lỗi dữ liệu!!!")
            continue
        
def validate_tring(text): 
    while True: 
        value = input(text).strip()
        if len(value)== 0: 
            print("Không được để trống")
            continue
        return value 

def check_id_player(player_id,players): 
    for index , player in enumerate(players): 
        if player_id.upper() == player["player_id"]: 
            return index 
    return -1 

def class_player(Match,Goal,assit): 
    classify = Match*1 + Goal*3 +assit*1
    if (classify < 15): 
        return classify ,"Cần thanh lý / Cho mượn"
    elif(classify >= 15 and classify< 30): 
        return classify ,"Dự bị chiến lược"
    elif(classify >= 30 and classify< 50): 
        return classify ,"Trụ cột đội bóng"
    elif(classify>= 50): 
        return classify ,"Ngôi sao đẳng cấp"
    
def add_player(players): 
    player_id  = validate_tring("Nhập mã cầu thủ:")
    index = check_id_player(player_id,players)

    if index != -1 : 
        print("Cầu thủ đã tồn tại!!!")
        return
    else: 
        Player_Name = validate_tring("Nhập tên cầu thủ:")
        Match = validate_number("Nhập trận đấu:")
        Goal = validate_number("Nhập số bàn thắng:")
        assit = validate_number("Nhập số kiến tạo:")
        classify,form = class_player(Match,Goal,assit)

        new_player ={
            "player_id":player_id, 
            "Player_Name":Player_Name, 
            "Match":Match, 
            "Goal":Goal,
            "assit":assit,
            "classify":classify,
            "form":form
        }
        players.append(new_player)

        print("Thêm cầu thủ thành công!!!")
        return
    
def update_player(players): 
    player_id  = validate_tring("Nhập mã cầu thủ cần cập nhật:")
    index = check_id_player(player_id,players)

    if index != -1 : 
        Player_Name = validate_tring("Nhập tên cầu thủ:")
        Match = validate_number("Nhập trận đấu:")
        Goal = validate_number("Nhập số bàn thắng:")
        assit = validate_number("Nhập số kiến tạo:")
        classify,form = class_player(Match,Goal,assit)

        players[index]["player_id"]=player_id
        players[index]["Player_Name"]=Player_Name
        players[index]["Match"]=Match
        players[index]["Goal"]=Goal
        players[index]["assit"]=assit
        players[index]["classify"]=classify
        players[index]["form"]=form

        print("Cập nhật cầu thủ thành công!!!")
        return
    else: 
        print("Không tìm thấy cầu thủ!!!")
        return
        
def delete_player(players):
    player_id  = validate_tring("Nhập mã cầu thủ cần cập nhật:")
    index = check_id_player(player_id,players)
    if index != -1 : 
        
        while True: 
            enter = validate_tring("Bạn có chắc muốn xóa cầu thủ ra khỏi danh sách(Y/N):").upper()
            if(enter =="Y"): 
                players.remove(players[index])
                print("Xóa cầu thủ thành công!!!")
                return
            elif(enter =="N"): 
                print("Đã Hủy xóa!!!")
                return
            else: 
                print("Dữ liệu không hợp lệ!!!!")
                continue 
        
    else: 
        print("Không tìm thấy cầu thủ!!!")
        return
def find_name_player(Player_Name,players): 
    for index, player in enumerate(players):
        if Player_Name.lower() in player["Player_Name"].lower():
            return index
    return -1


def find_player(players): 
    print("===Menu===")
    print("1.Tìm kiếm cầu thủ theo id")
    print("2.Tìm kiếm cầu thủ theo tên")
    print("3.Thoát")

    choice = validate_number("Nhập lựa chọn:")
    while True :
        match choice: 
            case 1: 
                player_id  = validate_tring("Nhập mã cầu thủ cần tìm:")
                index = check_id_player(player_id,players)
                if index != -1 : 
                    print(f"{index}"
                    f"Mã CT:{players[index]["player_id"]}-"
                    f"Tên CT:{players[index]["Player_Name"]}-"
                    f"Số trận:{players[index]["Match"]}-"
                    f"Bàn thắng:{players[index]["Goal"]}-"
                    f"Kiến Tạo:{players[index]["assit"]}-"
                    f"Phân loại:{players[index]["classify"]}-"
                    f"Phong độ:{players[index]["form"]}"    
                    )
                    return
                    
                else: 
                    print("Không tìm thấy cầu thủ!!!")
                    return
          
            case 2: 
                Player_Name = validate_tring("Nhập tên cầu thủ cần tìm:")
                index = find_name_player(Player_Name,players)
                if index!=-1: 
                    print(f"{index}"
                    f"Mã CT:{players[index]["player_id"]}-"
                    f"Tên CT:{players[index]["Player_Name"]}-"
                    f"Số trận:{players[index]["Match"]}-"
                    f"Bàn thắng:{players[index]["Goal"]}-"
                    f"Kiến Tạo:{players[index]["assit"]}-"
                    f"Phân loại:{players[index]["classify"]}-"
                    f"Phong độ:{players[index]["form"]}"    
                    )
                    return 
                else: 
                    print("Không tìm thấy cầu thủ !!!")
                    return
                
            case 3:
                print("Thoát !!!")
                break
            case _: 
                print("DỮ liệu lỗi!!!")


def count_form(players): 
    count_top1 = 0 
    count_top2 = 0 
    count_top3 = 0 
    count_top4 = 0 

    for player in players: 
        classify,form = class_player(player['Match'],player['Goal'],player['assit'])
        if form =="Ngôi sao đẳng cấp": 
            count_top1 += 1 
        elif form =="Trụ cột đội bóng":
            count_top2 += 1
        elif form =="Dự bị chiến lược":
            count_top3 += 1
        elif form =="Cần thanh lý / Cho mượn":
            count_top4 += 1
        
    print("Thống kê phong độ:")

    print(f"Ngôi sao đẳng cấp:{count_top1}")
    print(f"Trụ cột đội bóng:{count_top2}")
    print(f"Dự bị chiến lược:{count_top3}")
    print(f"Cần thanh lý / Cho mượn:{count_top4}")
    
        

def display(): 
    print("""
    =====Menu====
    1.Hiển thị danh sách 
    2.Tiếp nhận cầu thủ mới
    3.Cập nhật thông tin và chỉ số 
    4.Xóa cầu thủ 
    5.Tìm kiếm cầu thủ 
    6.Thống kê phân loại phong độ 
    7.Đánh giá phong độ tự động 
    8.Thoát

""")
def display_list_player(players): 
    if(len(players)==0):
        print("Danh sách cầu thủ trống")
        return
    for index , player in enumerate(players,start=1): 
        print(f"{index}"
              f"Mã CT:{player["player_id"]}-"
              f"Tên CT:{player["Player_Name"]}-"
              f"Số trận:{player["Match"]}-"
              f"Bàn thắng:{player["Goal"]}-"
              f"Kiến Tạo:{player["assit"]}-"
              f"Phân loại:{player["classify"]}-"
              f"Phong độ:{player["form"]}"    
              )
while True: 
    display()
    choice = validate_number("Nhập lựa chọn:")

    match choice: 
        case 1: 
            display_list_player(players)
        case 2: 
            add_player(players)
        case 3: 
            update_player(players)
        case 4: 
            delete_player(players)
        case 5: 
            find_player(players)
        case 6: 
            count_form(players)
        case 8: 
            print("Thoát chương trình!!!")
            break
        case _: 
            print("Dữ liệu lỗi")