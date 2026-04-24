from search.search_path import SearchPath
class GetPartner:
    def __init__(self, family_tree:dict, name:str):
        """TODO:"""
        self.family_tree: dict = family_tree
        self.name : str = name

    @staticmethod
    def get_partner(person_data:dict) -> str | None:
        """TODO:"""
        try:
            return next(iter(person_data['Partner']))
        except Exception as e:
            print(e)

    def get_partner_from_path(self) -> str | None:
        """TODO"""
        try:
            person_data : dict = SearchPath().find_person(self.family_tree, self.name)
            partner : str = self.get_partner(person_data)
            return partner
        except Exception as e:
            print(e)

    def has_partner_from_path(self)->bool:
        """TODO"""
        person_data = SearchPath().find_person(self.family_tree, self.name)
        if 'Partner' in person_data.keys():
            return True
        return False