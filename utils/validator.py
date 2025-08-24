def is_valid_contact(contact_data: dict) -> bool:
    """Check if all contact fields are non-empty"""
    return all(value.strip() != "" for value in contact_data.values())
