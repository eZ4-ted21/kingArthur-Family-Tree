from enum import Enum

class Task(Enum):
    ADD_CHILD = "ADD_CHILD"
    GET_RELATIONSHIP = "GET_RELATIONSHIP"

class Relationship(Enum):
    siblings = "Siblings"
    son = "Son"
    daughters = "Daughter"
    brother_in_law = "Brother-In-law"
    sister_in_law = "Sister-In-law"
    maternal_aunt = "Maternal-Aunt"
    paternal_aunt = "Paternal-Aunt"
    maternal_uncle = "Maternal-Uncle"
    paternal_uncle = "Paternal-Uncle"