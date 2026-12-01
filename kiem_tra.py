from tra_cuu import find_order


def run_tests():
    today = [
        {"code": "DH1001", "status": "Đang giao"},
        {"code": "DH1002", "status": "Đã giao"},
        {"code": "DH1003", "status": "Chờ lấy hàng"},
        {"code": "DH1004", "status": "Đang giao"},
    ]
    assert find_order(today, "DH1002") == (1, 2)
    assert find_order(today, "DH1004") == (3, 4)

    assert find_order(today, "DH9999") == (None, 4)

    assert find_order([], "DH1001") == (None, 0)

    week = [
        {"code": "DH0901", "status": "Đã giao"},
        {"code": "DH0902", "status": "Đã hủy"},
        {"code": "DH0903", "status": "Đang giao"},
    ]
    assert find_order(week, "DH0903") == (2, 3)
    assert find_order(week, "DH0902") == (None, 3)

    assert find_order(today, "DH1001") == (0, 1)
    assert find_order(today, "KHONG_CO") == (None, len(today))

    print("Tat ca 5 muc kiem tra deu dat!")


if __name__ == "__main__":
    run_tests()
