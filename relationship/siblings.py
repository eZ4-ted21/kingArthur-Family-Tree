from search.get_all_children import GetChildren
from models.relationship_models import Siblings

class GetSiblings:
    def __init__(self, family_tree : dict, name : str):
        """
        Initialize the GetSisterInLaw class
        :param family_tree: represents the family tree
        :param name: represents the target name in the family tree
        """
        self.family_tree = family_tree
        self.name = name

    def get_siblings(self) -> Siblings | None:
        """
        - A method for getting a siblings

        Attributes :
            relationship (list): holds the relationship list
            siblings (list): holds the return value from the siblings search

        Behavior :
            - calls get_all_children with the family_tree, name
            - return siblings search result with Siblings data type validation
        """
        try:
            siblings : list | None = None
            all_children : dict | None = GetChildren(self.family_tree, self.name).get_all_children()
            if isinstance(all_children, dict):
                cd_keys : list = list(all_children.keys())
                if len(cd_keys) > 1:
                    siblings = [cd for cd in cd_keys if not cd == self.name]
            return Siblings(result=siblings)
        except Exception as e:
            print(f'Error in get_siblings : {e}')