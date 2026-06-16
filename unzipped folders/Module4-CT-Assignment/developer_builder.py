class Developer:
    def __init__(self):
        self.curiosity = ""
        self.empathy = ""
        self.adaptability = ""

    def display_traits(self):
        print("\nBuilding your ideal developer...\n")

        print("Trait: Curiosity -", self.curiosity)
        print("Trait: Empathy -", self.empathy)
        print("Trait: Adaptability -", self.adaptability)

        print("\nTotal traits included: 3")


class DeveloperBuilder:
    def __init__(self):
        self.developer = Developer()

    def add_curiosity(self):
        self.developer.curiosity = (
            "Drives exploration of new tools and techniques"
        )
        return self

    def add_empathy(self):
        self.developer.empathy = (
            "Enhances team communication and user understanding"
        )
        return self

    def add_adaptability(self):
        self.developer.adaptability = (
            "Enables flexibility in changing environments"
        )
        return self

    def build(self):
        return self.developer


# Main Program

builder = DeveloperBuilder()

developer = (
    builder
    .add_curiosity()
    .add_empathy()
    .add_adaptability()
    .build()
)

developer.display_traits()