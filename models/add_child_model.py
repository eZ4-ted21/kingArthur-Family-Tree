from pydantic import BaseModel, RootModel
from typing import Dict, Literal

class ChildGender(BaseModel):
    """
    DataClass : ChildInfo

    Fields:
            Gender (str): represents the gender of the child
    """
    Gender: Literal["Male", "Female"]

class ChildModel(RootModel[Dict[str, ChildGender]]):
    """
    DataClass : ChildModel
    Inherits: RootModel[Dict[str, ChildInfo]]
    Represents children mapped by their names and only accepts Male or Female for the Gender.

    Example:
    {
        "Nick": {
            "Gender": "Male"
        }
    }
    """
    pass
