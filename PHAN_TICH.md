# Phân tích và thiết kế: bỏ mọi bài của một ca sĩ

## 1. Input / Output

| Chức năng | Đầu vào (kiểu dữ liệu) | Trả về khi hợp lệ | Trả về trong các bẫy |
|---|---|---|---|
| add_song(code, title, artist) | code: str, title: str, artist: str | "Đã thêm: <MÃ_BÀI> - <TÊN_BÀI> - <CA_SĨ>" (chuẩn hóa strip().upper() cho mã, strip() cho tên bài, strip().title() cho ca sĩ; thêm cuối trong O(1), tăng size) | Bẫy 1 (tên/mã viết thường hoặc dư khoảng trắng): vẫn chuẩn hóa và trả về "Đã thêm: ZM002 - Mưa đêm - Hoàng Lan". Bẫy 3 (thêm sau khi xóa ở cuối): nối tiếp vào tail mới (ZM004). Bẫy 4 (thêm sau khi xóa hết danh sách): khởi tạo lại head = tail = node, size = 1. |
| count_by_artist(artist) | artist: str | int — số bài khớp với artist.strip().title() (tách chuỗi theo " - " lấy phần tử thứ 3, chỉ số 2) | Bẫy 1: " HOÀNG LAN ", "hoàng lan", "Hoàng Lan" đều chuẩn hóa thành "Hoàng Lan" và đếm như nhau. Bẫy 5 / danh sách rỗng: trả về 0. |
| remove_by_artist(artist) | artist: str | "Đã bỏ <k> bài của <CA_SĨ>." (k >= 1, gỡ trực tiếp trên danh sách hiện có trong O(n), cập nhật head, tail, size) | Bẫy 1: tên ca sĩ trong thông báo dùng dạng chuẩn hóa title(). Bẫy 2 (nhiều bài liền nhau kể cả ở đầu): gỡ hết không bỏ sót node kế tiếp, cập nhật head. Bẫy 3 (xóa ở cuối): tail lùi đúng về node cuối còn lại. Bẫy 4 (xóa hết danh sách): head = None, tail = None, size = 0, trả về "Đã bỏ 2 bài của Hoàng Lan.". Bẫy 5 (không có bài nào hoặc danh sách rỗng): trả về "Không có bài nào của <CA_SĨ>.", giữ nguyên danh sách. |
| to_lines() | Không có tham số | list[str] gồm các dòng "1. <chuỗi_bài>", "2. <chuỗi_bài>", ... | Danh sách rỗng (head is None hoặc size == 0): trả về ["Danh sách phát đang trống."]. |

## 2. Giải pháp cho remove_by_artist

- Node cần giữ khi duyệt: Giữ prev (nút đứng ngay trước current, khởi tạo là None) và current (nút đang xét, khởi tạo là self.head). prev cần thiết ở danh sách liên kết đơn vì khi gỡ một nút ở giữa hoặc cuối, ta phải nối prev.next = current.next và có thể cập nhật self.tail = prev mà không thể đi lùi từ current.
- Sau khi gỡ một node, con trỏ duyệt có bước tiếp không? Vì sao? Không gán prev = current khi nút hiện tại bị gỡ; current chỉ chuyển sang nút kế tiếp (current = current.next sau khi đã trỏ prev.next hoặc self.head sang nút đó). Nếu vừa gỡ nút rồi bước sang nút sau mà bỏ qua kiểm tra nút đứng liền sau nó (hoặc gán prev sai), các node liền kề cùng ca sĩ sẽ bị bỏ sót.
- Cách xử lý các bài ở đầu danh sách: Khi prev is None (tức current đang là self.head) và khớp tên ca sĩ, ta dời self.head = current.next, giữ prev = None, giảm size đi 1 và tăng biến đếm số bài bị bỏ. Nhờ vòng lặp kiểm tra tiếp current mới (vốn là nút đầu mới), các bài cùng ca sĩ đứng liên tiếp ở đầu đều được gỡ sạch.
- Nơi xác định lại tail: Ngay tại bước gỡ node khi current is self.tail: gán self.tail = prev (nếu gỡ đúng node cuối khi danh sách chỉ còn 1 node thì prev là None, nên self.tail cũng thành None). Ngoài ra sau vòng lặp, nếu self.head is None thì đảm bảo self.tail = None.

## 3. Chạy tay: bỏ các bài của Hoàng Lan trên ví dụ sáu bài

| Bước | Con trỏ duyệt đang ở | Node đang xét | Gỡ hay giữ | Danh sách sau bước này |
|---|---|---|---|---|
| 1 | prev=None, current=ZM001 | ZM001 - Bình minh trên phố - Hoàng Lan | Gỡ (head -> ZM002, size=5, removed=1) | ZM002 -> ZM003 -> ZM004 -> ZM005 -> ZM006 (head=ZM002) |
| 2 | prev=None, current=ZM002 | ZM002 - Mưa đêm - Hoàng Lan | Gỡ (head -> ZM003, size=4, removed=2) | ZM003 -> ZM004 -> ZM005 -> ZM006 (head=ZM003) |
| 3 | prev=None, current=ZM003 | ZM003 - Đường về nhà - Minh Khôi | Giữ (prev=ZM003, current=ZM004) | ZM003 -> ZM004 -> ZM005 -> ZM006 (head=ZM003) |
| 4 | prev=ZM003, current=ZM004 | ZM004 - Phố cũ - Hoàng Lan | Gỡ (ZM003.next -> ZM005, size=3, removed=3) | ZM003 -> ZM005 -> ZM006 (head=ZM003, tail=ZM006) |
| 5 | prev=ZM003, current=ZM005 | ZM005 - Gió qua thềm - Thu An | Giữ (prev=ZM005, current=ZM006) | ZM003 -> ZM005 -> ZM006 |
| 6 | prev=ZM005, current=ZM006 | ZM006 - Ngày nắng - Thu An | Giữ (prev=ZM006, current=None) | ZM003 -> ZM005 -> ZM006 (size=3, tail=ZM006) |

## 4. Mã giả của remove_by_artist
text
HAM remove_by_artist(artist):
    target <- chuan_hoa_ten_ca_si(artist)   # artist.strip().title()
    prev <- None
    current <- self.head
    removed <- 0

    KHI current != None:
        song_artist <- tach_ten_ca_si(current.value)
        NEU song_artist == target:
            next_node <- current.next
            NEU prev == None:
                self.head <- next_node
            NGUOC_LAI:
                prev.next <- next_node

            NEU current == self.tail:
                self.tail <- prev

            self.size <- self.size - 1
            removed <- removed + 1
            current <- next_node
        NGUOC_LAI:
            prev <- current
            current <- current.next

    NEU self.head == None:
        self.tail <- None

    NEU removed == 0:
        TRA VE "Không có bài nào của " + target + "."
    TRA VE "Đã bỏ " + str(removed) + " bài của " + target + "."

## 5. Big-O thời gian (n là số bài)

| Chức năng | Big-O | Lý do |
|---|---|---|
| add_song | O(1) | Chuẩn hóa chuỗi độ dài cố định và nối trực tiếp vào self.tail trong thời gian hằng số. |
| count_by_artist | O(n) | Duyệt tuần tự qua tối đa toàn bộ n node của danh sách liên kết đơn. |
| remove_by_artist | O(n) | Chỉ duyệt danh sách một lượt từ đầu đến cuối; mỗi node được xét và gỡ (nếu khớp) trong O(1) |
| to_lines | O(n) | Duyệt qua cả n node để tạo danh sách các dòng hiển thị đánh số từ 1. |

Cách "tìm và bỏ một bài" lặp lại nhiều lần tốn O(k \cdot n) (trong trường hợp xấu nhất khi xóa k bài hoặc O(n^2) khi xóa liên tiếp nhiều bài trên danh sách n phần tử), vì mỗi lần gọi tìm và xóa đều phải duyệt lại từ head qua các phần tử phía trước.
