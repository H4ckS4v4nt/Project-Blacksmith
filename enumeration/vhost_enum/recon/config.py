from dataclasses import dataclass


@dataclass
class Config:
    target: str
    ip: str | None = None
    output_dir: str = "reports"
    timeout: int = 300