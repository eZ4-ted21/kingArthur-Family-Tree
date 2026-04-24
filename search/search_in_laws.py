from search.search_path import SearchPath
from search.search_gender import GetGender
from search.search_partner import GetPartner
from relationship.siblings import GetSiblings
from abc import ABC

class InLaws(ABC):

    def get_in_laws(self, family_tree : dict, name: str, person_data: dict, in_law_gender: str, siblings_target_gender : str) -> list[str] | None:
        pass

    def filter_in_laws(self, family_tee : dict , sibling:str, in_law_gender:str) -> bool:
        pass

class GetInLawsFromPartner(InLaws):

    def get_in_laws(self, family_tree : dict, name: str, person_data: dict, in_law_gender: str, siblings_target_gender : str) -> list | None:
        """TODO : """
        try:
            in_laws_from_partner : list | None = None
            path: list = SearchPath().find_path(family_tree,name)
            if path[-2] == 'Partner':
                partner_name:str = path[-3]
                siblings: list | None = GetSiblings(family_tree, partner_name).get_siblings().result
                if isinstance(siblings, list) and len(siblings):
                    in_laws_from_partner = [sb for sb in siblings if self.filter_in_laws(family_tree, sb, in_law_gender)]
            return in_laws_from_partner
        except Exception as e:
            print(e)

    def filter_in_laws(self, family_tree : dict, sibling:str, in_law_gender:str) -> bool:
        """TODO : """
        gender: str = GetGender(family_tree, sibling).get_gender_from_path()
        if gender == in_law_gender:
            return True
        return False


class GetInLawsFromSiblings(InLaws):

    def get_in_laws(self, family_tree : dict, name: str, person_data: dict, in_law_gender: str, siblings_target_gender : str) -> list | None:
        """TODO : """
        try:
            in_laws_from_siblings : list | None = []
            siblings : list | None = GetSiblings(family_tree, name).get_siblings().result
            if isinstance(siblings, list) and  len(siblings):
                selected_siblings: list = [sib for sib in siblings if self.filter_in_laws(family_tree, sib, siblings_target_gender)]
                if len(selected_siblings):
                    for ss in selected_siblings:
                        in_laws_from_siblings.append(GetPartner(family_tree, ss).get_partner_from_path())
            return in_laws_from_siblings
        except Exception as e:
            print(e)

    def filter_in_laws(self, family_tree : dict, sibling:str, target_gender:str) -> bool:
        """TODO : """
        gender : str = GetGender(family_tree, sibling).get_gender_from_path()
        has_partner : bool = GetPartner(family_tree, sibling).has_partner_from_path()
        if gender == target_gender and has_partner:
            return True
        return False


class GetAllInLaws:
    def __init__(self, family_tree : dict, name: str, person_data: dict, in_law_gender: str, siblings_target_gender : str):
        self.family_tree = family_tree
        self.name = name
        self.person_data = person_data
        self.in_law_gender = in_law_gender
        self.siblings_target_gender = siblings_target_gender

    def get_in_laws(self) -> list[str] | None:
        """TODO : """
        try:
            result : list[str] | None = None

            # Spouses Brothers Sister
            in_laws_from_partner : list | None = (GetInLawsFromPartner()
                                                  .get_in_laws(self.family_tree,
                                                                self.name,
                                                                self.person_data,
                                                                self.in_law_gender,
                                                                self.siblings_target_gender)
                                                  )
            if isinstance(in_laws_from_partner, list) and len(in_laws_from_partner):
                result = in_laws_from_partner

            #Partners of Siblings
            in_laws_from_siblings : list | None = (GetInLawsFromSiblings()
                                                   .get_in_laws(self.family_tree,
                                                                self.name,
                                                                self.person_data,
                                                                self.in_law_gender,
                                                                self.siblings_target_gender)
                                                   )
            if isinstance(in_laws_from_siblings, list) and len(in_laws_from_siblings):
                result = in_laws_from_siblings

            return result
        except Exception as e:
            print(e)