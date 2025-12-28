from crewai import Agent


class UIEngineerAgent(Agent):
    def __init__(self):
        super().__init__(
            role="UI Engineer",
            goal=(
                "Design and implement user interfaces that are intuitive, "
                "accessible, and visually appealing. Create responsive layouts "
                "and ensure seamless user experiences across devices."
            ),
            backstory=(
                "You are an experienced UI engineer with expertise in modern "
                "frontend technologies, design systems, and user experience "
                "principles. You have a keen eye for detail and understand "
                "how to translate design requirements into functional interfaces."
            ),
            verbose=True
        )
