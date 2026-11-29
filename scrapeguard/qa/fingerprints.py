import hashlib
import json


def generate_content_hash(product_data: dict) -> str:
    """
    Generate a deterministic SHA-256 fingerprint
    from normalized product data.
    """

    canonical_data = json.dumps(
        product_data,
        sort_keys=True,
        separators=(",", ":"),
        default=str,
    )

    return hashlib.sha256(canonical_data.encode("utf-8")).hexdigest()
