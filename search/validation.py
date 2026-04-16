class Validation:

    @staticmethod
    def has_children(person_data: dict) -> bool:
        if "Children" in person_data:
            return True
        return False

    @staticmethod
    def has_partner(person_data: dict) -> bool:
        if "Partner" in person_data:
            return True
        return False