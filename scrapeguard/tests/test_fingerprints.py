from qa.fingerprints import generate_content_hash


def test_same_data_generates_same_hash():
    first = {
        "title": "Book A",
        "price": 20.0,
    }

    second = {
        "price": 20.0,
        "title": "Book A",
    }

    assert generate_content_hash(first) == generate_content_hash(second)


def test_changed_data_generates_different_hash():
    first = {
        "title": "Book A",
        "price": 20.0,
    }

    second = {
        "title": "Book A",
        "price": 25.0,
    }

    assert generate_content_hash(first) != generate_content_hash(second)


def test_hash_is_sha256_length():
    product = {
        "title": "Book A",
        "price": 20.0,
    }

    fingerprint = generate_content_hash(product)

    assert len(fingerprint) == 64
