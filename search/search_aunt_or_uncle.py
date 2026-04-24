from search.search_path import SearchPath
from search.search_children import GetChildrenThroughMother
from search.search_gender import GetGender

aunt_or_uncle_map: dict[str, dict[str, int] | dict[str, str]] = {
    "maternal" : {
        "name_index" : 3,
        "path_index" : 4,
    },
    "paternal" : {
        "name_index" : 5,
        "path_index" : 6,
    },
    "aunt" :
        {
            "gender":"Female"
        },
    "uncle" :
        {
            "gender":"Male"
        }
}

class AuntOrUncle:
    def __init__(self, family_tree : dict, name : str):
        """TODO : """
        self.family_tree = family_tree
        self.name = name

    def get_aunt_or_uncle(self, parent : str, aunt_or_uncle: str) ->list[str] | None:
        """TODO : """
        try:
            selected_aunt_or_uncle : list[str] | None = None
            parent_data : dict = self.family_tree
            aunt_or_uncle_gender : str = str(aunt_or_uncle_map[aunt_or_uncle]["gender"])
            parent_name_index : int = aunt_or_uncle_map[parent]["name_index"]
            parent_path_index : int = aunt_or_uncle_map[parent]["path_index"]

            path : list = SearchPath().find_path(self.family_tree, self.name)
            if path[-2] == 'Children' and len(path) > parent_path_index:
                parent_name : str = path[-parent_name_index]
                for p in path[:-parent_path_index]:
                    parent_data = parent_data[p]
                aunt_or_uncle : dict = GetChildrenThroughMother().get_children_through_mother(parent_data)
                if isinstance(aunt_or_uncle, dict):
                    children : list = list(aunt_or_uncle.keys())
                    if len(children) > 0:
                        if parent_name in children:
                            children.remove(parent_name)
                        if len(children) > 0:
                            selected_aunt_or_uncle : list[str] | None = [ch for ch in children if GetGender.get_gender(aunt_or_uncle[ch]) == aunt_or_uncle_gender]
                            selected_aunt_or_uncle = None if len(selected_aunt_or_uncle) == 0 else selected_aunt_or_uncle
            return selected_aunt_or_uncle
        except Exception as e:
            print(e)