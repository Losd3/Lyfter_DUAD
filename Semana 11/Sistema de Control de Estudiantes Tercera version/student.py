class Student:
    def __init__(self, full_name, group, subjects):
        self.full_name = full_name
        self.group = group
        self.subjects = subjects

    def calculate_average(self):
        return round(sum(self.subjects.values()) / len(self.subjects), 2)

    def to_dict(self):
        return {
            "full_name": self.full_name,
            "group": self.group,
            "spanish": self.subjects.get("spanish", ""),
            "english": self.subjects.get("english", ""),
            "social_studies": self.subjects.get("social_studies", ""),
            "science": self.subjects.get("science", ""),
        }

    @classmethod
    def from_dict(cls, data):
        return cls(
            full_name=data["full_name"],
            group=data["group"],
            subjects={
                "spanish": int(data["spanish"]),
                "english": int(data["english"]),
                "social_studies": int(data["social_studies"]),
                "science": int(data["science"]),
            },
        )
