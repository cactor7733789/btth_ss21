from energy import calculate_energy_financials


def test_no_discount():
    devices = [
        {
            "id": "M01",
            "location": "A",
            "old_index": 0,
            "new_index": 1000,
            "status": "Normal"
        }
    ]

    total_energy, discount_percent, final_cost = calculate_energy_financials(devices)

    assert total_energy == 1000
    assert discount_percent == 0
    assert final_cost == 3000000


def test_with_discount():
    devices = [
        {
            "id": "M01",
            "location": "A",
            "old_index": 0,
            "new_index": 50000,
            "status": "Normal"
        }
    ]

    total_energy, discount_percent, final_cost = calculate_energy_financials(devices)

    assert total_energy == 50000
    assert discount_percent == 3
    assert final_cost == 145500000


def test_multiple_devices():
    devices = [
        {
            "id": "M01",
            "location": "A",
            "old_index": 1000,
            "new_index": 6000,
            "status": "Normal"
        },
        {
            "id": "M02",
            "location": "B",
            "old_index": 2000,
            "new_index": 7000,
            "status": "Normal"
        }
    ]

    total_energy, discount_percent, final_cost = calculate_energy_financials(devices)

    assert total_energy == 10000
    assert discount_percent == 0
    assert final_cost == 30000000