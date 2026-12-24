class JobPost:
	KNOWN_SKILLS = {"python", "sql", "docker", "aws", "rag", "fastapi", "git", "pandas"}
	def __init__(self,title,company,description):
		self.title=title
		self.company=company
		self.description=description
		clean_words=[word.strip(".,!") for word in description.lower().split()]
		self.skills={word for word in clean_words if word in JobPost.KNOWN_SKILLS}
	def match_percent(self,my_skills):
		my_skills=set(my_skills)
		if not len(self.skills):
			return 0
		return round((len(self.skills & my_skills)/len(self.skills)*100),1)
	def missing_skills(self,my_skills):
		return self.skills-set(my_skills)
	def __str__(self):
    		skills_text = ", ".join(sorted(self.skills)) if self.skills else "none"
    		return f"{self.title} @ {self.company} | skills: {skills_text}"
	@staticmethod
	def clean_text(text):
		return [word.strip(",.!").lower() for word in text.split()]
	@classmethod
	def from_dict(cls,data):
		return cls(data["title"],data["company"],data["description"])
	@property
	def skill_count(self):
		return len(self.skills)
	def __repr__(self):
		return f"JobPost({self.title!r}, {self.company!r})"
	def __eq__(self,other):
		if not isinstance(other,JobPost):
			return NotImplemented
		return (self.title.lower()==other.title.lower() and self.company.lower()==other.company.lower())
class RemoteJobPost(JobPost):
	def __init__(self, title, company, description, timezone):
		super().__init__(title,company,description)
		self.timezone=timezone
	def __str__(self):
		base=super().__str__()
		return f"{base} | remote ({self.timezone})"