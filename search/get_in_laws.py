from search_path import SearchPath
from search.search_gender import GetGender
from search.search_partner import GetPartner
from relationship.siblings import GetSiblings

class InLaws:
    def __init__(self, family_tree : dict, name: str, person_data: dict, in_law_gender: str, siblings_target_gender : str):
        """TODO : """
        self.family_tree = family_tree
        self.name = name
        self.person_data = person_data
        self.in_law_gender = in_law_gender
        self.siblings_target_gender = siblings_target_gender
        # self.in_laws = []

    def _get_in_laws_from_partner(self) -> list | None:
        """TODO : """
        try:
            in_laws_from_partner : list | None = None
            path: list = SearchPath().find_path(self.family_tree, self.name)
            if path[-2] == 'Partner':
                partner_name:str = path[-3]
                siblings: list | None = GetSiblings(self.family_tree, partner_name).get_siblings().result
                if isinstance(siblings, list) and len(siblings):
                    in_laws_from_partner = [sb for sb in siblings if self._filter_in_laws(sb, self.in_law_gender)]
            return in_laws_from_partner
        except Exception as e:
            print(e)

    def _filter_in_laws(self, sibling:str, in_law_gender:str) -> bool:
        """TODO : """
        gender: str = GetGender(self.family_tree, sibling).get_gender_from_path()
        if gender == in_law_gender:
            return True
        return False

    def get_in_laws_from_siblings(self) -> list | None:
        """TODO : """
        try:
            in_laws_from_siblings : list | None = []
            siblings : list | None = GetSiblings(self.family_tree, self.name).get_siblings().result
            if isinstance(siblings, list) and  len(siblings):
                selected_siblings: list = [sib for sib in siblings if self._filter_siblings_in_laws(sib, self.siblings_target_gender)]
                if len(selected_siblings):
                    for ss in selected_siblings:
                        in_laws_from_siblings.append(GetPartner(self.family_tree, ss).get_partner_from_path())
            return in_laws_from_siblings
        except Exception as e:
            print(e)

    def _filter_siblings_in_laws(self,sibling:str, target_gender:str) -> bool:
        """TODO : """
        gender : str = GetGender(self.family_tree, sibling).get_gender_from_path()
        has_partner : bool = GetPartner(self.family_tree, sibling).has_partner_from_path()
        if gender == target_gender and has_partner:
            return True
        return False

    def get_in_laws(self) -> list[str] | None:
        """TODO : """
        try:
            result : list[str] | None = None

            # Spouses Brothers Sister
            in_laws_from_partner : list | None = self._get_in_laws_from_partner()
            if isinstance(in_laws_from_partner, list) and len(in_laws_from_partner):
                result = in_laws_from_partner

            #Partners of Siblings
            in_laws_from_siblings : list | None = self.get_in_laws_from_siblings()
            if isinstance(in_laws_from_siblings, list) and len(in_laws_from_siblings):
                result = in_laws_from_siblings

            return result
        except Exception as e:
            print(e)
