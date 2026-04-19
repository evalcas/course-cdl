from dataclasses import dataclass
from typing import List, Optional


@dataclass
class Block:
    type: str
    content: str
    metadata: Optional[dict] = None


@dataclass
class Lecture:
    id: str
    title: str
    week: str
    objectives: List[str]
    blocks: List[Block]