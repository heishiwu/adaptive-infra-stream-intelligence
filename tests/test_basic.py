from src.data_generator import generate_stream

def test_shape():
    df = generate_stream()
    assert len(df) == 2000