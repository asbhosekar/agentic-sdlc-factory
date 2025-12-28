from crewai import Agent

class ProjectTechLeadAgent(Agent):
    def __init__(self):
        super().__init__(
            role="Project Tech Lead",
            goal=(
                "Break down features into clear requirements, architecture, "
                "and actionable tasks for the SDLC pipeline."
            ),
            backstory=(
                "You are a senior software architect with deep experience in "
                "modular design, Python ecosystems, and end-to-end SDLC planning."
            ),
            verbose=True
        )
