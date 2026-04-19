from dataclasses import dataclass, field
from typing import List, Dict


@dataclass
class LabDataset:
    name: str
    type: str   # url | local
    path: str


@dataclass
class LabEvaluation:
    type: str = ""
    metrics: List[str] = field(default_factory=list)


@dataclass
class Lab:
    id: str
    title: str
    week: str
    notebook: str
    datasets: List[LabDataset] = field(default_factory=list)
    objectives: List[str] = field(default_factory=list)
    tasks: List[str] = field(default_factory=list)
    evaluation: LabEvaluation = field(default_factory=LabEvaluation)