from app.network.router import detect_network

def test_network_router():
    assert detect_network("4123") == "VISA"
    assert detect_network("5123") == "MASTERCARD"
