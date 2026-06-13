from main import calculate_financials


def test_financials_no_discount():
    mock_devices = [
        {"old_index": 0, "new_index": 10000},
        {"old_index": 100, "new_index": 20100},
    ]

    total_kwh, base_cost, discount, final_cost = calculate_financials(mock_devices)

    assert total_kwh == 30000
    assert base_cost == 90000000
    assert discount == 0.0
    assert final_cost == 90000000


def test_financials_with_discount():
    mock_devices = [
        {"old_index": 0, "new_index": 40000},
        {"old_index": 1000, "new_index": 21000},
    ]

    total_kwh, base_cost, discount, final_cost = calculate_financials(mock_devices)

    assert total_kwh == 60000
    assert base_cost == 180000000
    assert discount == 5400000.0
    assert final_cost == 174600000.0


def test_financials_empty_list():
    mock_devices = []

    total_kwh, base_cost, discount, final_cost = calculate_financials(mock_devices)

    assert total_kwh == 0
    assert base_cost == 0
    assert discount == 0
    assert final_cost == 0
