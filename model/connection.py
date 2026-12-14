from dataclasses import dataclass

@dataclass
class Connection:
    artist1 : int
    artist2 : str
    n_genres : int

    def __str__(self):
        return f"{self.id}, {self.name}"

    def __hash__(self):
        return hash(self.id)