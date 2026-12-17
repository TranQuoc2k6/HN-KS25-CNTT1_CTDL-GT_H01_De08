"""Mục 4.2 (Pha 1) và Mục 4.6 (Pha 2): hàng đơn giặt chờ giặt của tiệm CleanPro.

Đơn giặt đến trước được giặt trước. Mỗi phần tử trong hàng là mã đơn giặt (chuỗi).
LinkedQueue lưu dữ liệu bằng các Node nối nhau (head, tail); không dùng list hay collections.deque bên trong.
"""


class Node:
    def __init__(self, value, next=None):
        self.value = value
        self.next = next


class LinkedQueue:
    def __init__(self):
        self.head = None    # node đầu hàng (đơn giặt sắp được giặt)
        self.tail = None    # node cuối hàng (đơn giặt vừa đến)
        self._size = 0

    def is_empty(self):
        """Có sẵn."""
        return self.head is None

    def peek(self):
        """Có sẵn. Trả về giá trị ở đầu hàng, không lấy ra."""
        if self.head is None:
            raise IndexError("hàng đợi rỗng")
        return self.head.value

    def to_list(self):
        """Có sẵn. Trả về list các giá trị từ đầu đến cuối hàng (dùng khi chạy thử)."""
        ket_qua = []
        current = self.head
        while current is not None:
            ket_qua.append(current.value)
            current = current.next
        return ket_qua

    def enqueue(self, value):
        """Thêm value vào cuối hàng trong O(1)."""
        # HOAN_THIEN
        if self.tail is None:
            self.head = self.tail = Node(value)
        else:
            self.tail.next = Node(value)
            self.tail = self.tail.next
        self._size += 1

    def dequeue(self):
        """Lấy và trả về giá trị ở đầu hàng trong O(1). Hàng rỗng báo IndexError("hàng đợi rỗng")
        (gọi self.peek() hoặc chép dòng raise trong peek() đều được)."""
        # HOAN_THIEN
        if self.head is None:
            return IndexError("hàng đợi rỗng")
        value = self.head.value
        self.head = self.head.next
        if self.head is None:
            self.tail = None
        self._size -= 1
        return value

    def size(self):
        """Trả về số phần tử trong hàng, O(1)."""
        # HOAN_THIEN
        return self._size

    def roi_hang(self, value):
        """PHA 2 (Mục 4.6). Đơn giặt có mã đơn giặt value rời hàng: bỏ node đầu tiên có giá trị value.
        Có thì trả True, không có thì trả False và hàng giữ nguyên."""
        # Bước 1: tìm node đầu tiên có giá trị value, đồng thời nhớ node đứng trước nó.
        truoc = None
        hien_tai = self.head
        while hien_tai is not None and hien_tai.value != value:
            truoc = hien_tai
            hien_tai = hien_tai.next

        # Không tìm thấy (kể cả hàng rỗng): giữ nguyên hàng.
        if hien_tai is None:
            return False

        # Bước 2: gỡ node.
        if truoc is None:                 # node cần bỏ là node đầu hàng
            self.head = hien_tai.next
        else:                             # node ở giữa hoặc cuối hàng
            truoc.next = hien_tai.next

        if hien_tai is self.tail:         # node cần bỏ là node cuối hàng (kể cả đơn giặt duy nhất)
            self.tail = truoc             # truoc là None nếu hàng chỉ có 1 node -> tail = None

        self._size -= 1
        return True