class Issue:
    pass

class Initializer: 
    def __init__(self, project_prompt : list[str], languages : list[str], sources : list[str]):
        self.project_prompt = project_prompt
        self.languages = languages
        self.sources = sources
        self.recommended_sources = []
        self.issues = []
        self.resolved = []

    def mark_issue(issue: str):
        # create a new issue
        # embed and compare to global_ids
        # mark it 
        pass

    def resolve_issue(local_id: int):
        # lookup local_id -> global_id mapping in db
        # make request to mark it complete in cloud
        pass



def __main__():
    project_prompt = input("What is your project about?\n")

    languages_raw = input("What languages are you using?\n")

    sources_raw = input("What are some sources you want me to keep in mind? Split them by comma\n")


    languages = [language.strip() for language in languages_raw.split(',')]
    sources = [source.strip() for source in sources_raw.split(',')]

    Initializer(project_prompt, languages, sources)
    
__main__()