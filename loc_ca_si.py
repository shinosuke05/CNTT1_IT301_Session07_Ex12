"""Bỏ mọi bài của một ca sĩ khỏi danh sách phát: danh sách liên kết đơn, mỗi node giữ chuỗi "MÃ_BÀI - TÊN_BÀI - CA_SĨ"."""


class Node:
    def __init__(self, value, next=None):
        self.value = value
        self.next = next


class ArtistPlaylist:
    def __init__(self):
        self.head = None    # bài đầu danh sách phát
        self.tail = None    # bài cuối danh sách phát
        self.size = 0       # số bài

    def _normalize_artist(self, artist):
        return artist.strip().title()

    def _extract_artist(self, song_text):
        parts = song_text.split(" - ")
        return parts[2]

    def add_song(self, code, title, artist):
        """Thêm một bài vào cuối danh sách phát. Trả về thông báo (xem đề, mục 2.1)."""
        clean_code = code.strip().upper()
        clean_title = title.strip()
        clean_artist = self._normalize_artist(artist)
        song_entry = f"{clean_code} - {clean_title} - {clean_artist}"

        new_node = Node(song_entry)
        if self.tail is None:
            # Danh sách rỗng: cả head và tail đều trỏ tới node mới
            self.head = new_node
            self.tail = new_node
        else:
            # Nối node mới vào sau tail hiện tại rồi cập nhật tail
            self.tail.next = new_node
            self.tail = new_node

        self.size += 1
        return f"Đã thêm: {song_entry}"

    def count_by_artist(self, artist):
        """Trả về số bài của ca sĩ artist trong danh sách phát (xem đề, mục 2.2)."""
        target_artist = self._normalize_artist(artist)
        total = 0
        current = self.head

        while current is not None:
            if self._extract_artist(current.value) == target_artist:
                total += 1
            current = current.next

        return total

    def remove_by_artist(self, artist):
        """Bỏ mọi bài của ca sĩ artist. Trả về thông báo (xem đề, mục 2.3)."""
        target_artist = self._normalize_artist(artist)
        prev = None
        current = self.head
        removed_count = 0

        while current is not None:
            next_node = current.next
            if self._extract_artist(current.value) == target_artist:
                if prev is None:
                    # Gỡ node đầu danh sách: dời head sang node kế tiếp
                    self.head = next_node
                else:
                    # Gỡ node ở giữa hoặc cuối: nối prev bỏ qua current
                    prev.next = next_node

                if current is self.tail:
                    # Gỡ trúng node cuối: lùi tail về prev (hoặc None nếu rỗng)
                    self.tail = prev

                self.size -= 1
                removed_count += 1
                current = next_node
            else:
                prev = current
                current = next_node

        if self.head is None:
            # Đảm bảo tail đồng bộ thành None khi danh sách rỗng hoàn toàn
            self.tail = None

        if removed_count == 0:
            return f"Không có bài nào của {target_artist}."
        return f"Đã bỏ {removed_count} bài của {target_artist}."

    def to_lines(self):
        """Trả về list các dòng hiển thị danh sách phát (xem đề, mục 2.4)."""
        if self.head is None or self.size == 0:
            return ["Danh sách phát đang trống."]

        lines = []
        index = 1
        current = self.head
        while current is not None:
            lines.append(f"{index}. {current.value}")
            index += 1
            current = current.next

        return lines


if __name__ == "__main__":
    playlist = ArtistPlaylist()
    print(playlist.add_song("ZM001", "Bình minh trên phố", "Hoàng Lan"))
    print(playlist.add_song("  zm002 ", " Mưa đêm ", "  hoàng lan "))
    print(playlist.add_song("ZM003", "Đường về nhà", "Minh Khôi"))
    print(playlist.add_song("ZM004", "Phố cũ", "Hoàng Lan"))
    print(playlist.add_song("ZM005", "Gió qua thềm", "Thu An"))
    print(playlist.add_song("ZM006", "Ngày nắng", "Thu An"))
    print("Số bài của Hoàng Lan:", playlist.count_by_artist(" HOÀNG LAN "))
    print(playlist.remove_by_artist("hoàng lan"))
    for line in playlist.to_lines():
        print(line)
    print(playlist.remove_by_artist("Hoàng Lan"))
    print(playlist.remove_by_artist("Thu An"))
    print("Số bài:", playlist.size, "| bài cuối:", playlist.tail.value)
    print(playlist.add_song("ZM007", "Đêm thành phố", "Minh Khôi"))
    print(playlist.remove_by_artist("minh khôi"))
    for line in playlist.to_lines():
        print(line)
        