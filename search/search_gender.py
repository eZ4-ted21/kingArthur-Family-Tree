from search.search_path import SearchPath
class GetGender:

    def __init__(self, family_tree: dict, name: str):
        """TODO : """
        self.family_tree: dict = family_tree
        self.name: str = name

    @staticmethod
    def get_gender(person_data: dict) -> str:
        """TODO : """
        return person_data["Gender"]

    def get_gender_from_path(self) -> str | None:
        """TODO : """
        try:
            person_data: dict = SearchPath().find_person(self.family_tree, self.name)
            gender: str = self.get_gender(person_data)
            return gender
        except Exception as e:
            print(e)