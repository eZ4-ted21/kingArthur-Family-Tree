from search_path import SearchPath
from search.search_children import GetChildren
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
            parent_path : dict = self.family_tree
            aunt_or_uncle_gender : str = aunt_or_uncle_map[aunt_or_uncle]["gender"]
            parent_name_index : int = aunt_or_uncle_map[parent]["name_index"]
            parent_path_index : int = aunt_or_uncle_map[parent]["path_index"]

            path : list = SearchPath().find_path(self.family_tree, self.name)
            if path[-2] == 'Children' and len(path) > parent_path_index:
                parent_name : str = path[-parent_name_index]
                for p in path[:-parent_path_index]:
                    parent_path = parent_path[p]
                children : dict = GetChildren.get_all_your_parent_children(parent_path)
                if isinstance(children, dict):
                    ch_list : list = [ch for ch in list(children.keys())]
                    if len(ch_list):
                        if parent_name in ch_list:
                            ch_list.remove(parent_name)
                        if len(ch_list):
                            selected_aunt_or_uncle = [cl for cl in ch_list if GetGender.get_gender(children[cl]) == aunt_or_uncle_gender]
            return selected_aunt_or_uncle
        except Exception as e:
            print(e)