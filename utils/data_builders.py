def build_customer(**overrides):
    data = {"first": "Asha", "last": "Nair", "postal": "682001"}
    data.update(overrides)
    return data
