from pydantic import BaseModel
from typing import Optional

class RelationshipOutputBaseModel(BaseModel):
    """
        Data Class: RelationshipOutputModel

        Fields:
            result (Optional[list[str]] | None): represents the result of the relationship search
        """
    result : Optional[list[str]] | None = None

class PaternalAunt(RelationshipOutputBaseModel):
    """
    Data Class: PaternalAunt

    - inherits RelationshipOutputBaseModel
    """
    pass

class PaternalUncle(RelationshipOutputBaseModel):
    """
    Data Class: PaternalUncle

    - inherits RelationshipOutputBaseModel
    """
    pass

class MaternalAunt(RelationshipOutputBaseModel):
    """
    Data Class: MaternalAunt

    inherits RelationshipOutputBaseModel
    """
    pass

class MaternalUncle(RelationshipOutputBaseModel):
    """
    Data Class: MaternalUncle
    - inherits RelationshipOutputBaseModel
    """
    pass

class BrotherInLaw(RelationshipOutputBaseModel):
    """
    Data Class: BrotherInLaw
    - inherits RelationshipOutputBaseModel
    """
    pass

class SisterInLaw(RelationshipOutputBaseModel):
    """
    Data Class: SisterInLaw
    - inherits RelationshipOutputBaseModel
    """
    pass

class Daughters(RelationshipOutputBaseModel):
    """
    Data Class: Daughters
    - inherits RelationshipOutputBaseModel
    """
    pass

class Sons(RelationshipOutputBaseModel):
    """
    Data Class: Sons
    - inherits RelationshipOutputBaseModel
    """
    pass

class Siblings(RelationshipOutputBaseModel):
    """
    Data Class: Siblings
    - inherits RelationshipOutputBaseModel
    """
    pass
