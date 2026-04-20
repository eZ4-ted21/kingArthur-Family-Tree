from search_path import SearchPath
from search.validation import Validation

class GetChildren:
    def __init__(self, family_tree : dict, name : str):
        """TODO : """
        self.family_tree = family_tree
        self.name = name

    @staticmethod
    def get_all_your_parent_children(person_data : dict) -> dict | None:
        """TODO : """
        try:
            children : list | None = None
            if Validation().has_children(person_data):
                children = person_data["Children"]
            return children
        except Exception as e:
            print(f'Error on get_all_your_parent_children:{e}')

    def get_all_children(self)-> dict | None:
        """TODO : """
        try:
            parent_path : dict = self.family_tree
            path : list = SearchPath().find_path(self.family_tree, self.name)
            if path[-2]=='Children':
                for key in path[:-2]:
                    parent_path = parent_path[key]
            children : dict = self.get_all_your_parent_children(parent_path)
            return children
        except Exception as e:
            print(f'Error on get_all_children:{e}')