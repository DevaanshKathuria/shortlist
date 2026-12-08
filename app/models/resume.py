from pydantic import BaseModel, EmailStr, Field


class Location(BaseModel):
    city: str | None = None
    state: str | None = None
    country: str | None = None


class Experience(BaseModel):
    role: str
    company: str | None = None
    start: str | None = None
    end: str | None = None
    description: list[str] = Field(default_factory=list)


class Project(BaseModel):
    name: str
    description: list[str] = Field(default_factory=list)
    stack: list[str] = Field(default_factory=list)


class Leadership(BaseModel):
    role: str
    start_year: str | None = None
    end_year: str | None = None
    description: list[str] = Field(default_factory=list)


class Education(BaseModel):
    degree: str
    institution: str
    start_year: str | None = None
    end_year: str | None = None
    cgpa: str | None = None


class Certificate(BaseModel):
    name: str
    issuer: str | None = None
    date: str | None = None
    description: list[str] = Field(default_factory=list)


class Skill(BaseModel):
    name: str
    source_quotes: list[str] = Field(default_factory=list)
    verified: bool = False


class Candidate(BaseModel):
    name: str
    role: str | None = None
    emails: list[EmailStr] = Field(default_factory=list)
    github: str | None = None
    location: Location | None = None
    experience: list[Experience] = Field(default_factory=list)
    projects: list[Project] = Field(default_factory=list)
    leadership: list[Leadership] = Field(default_factory=list)
    certificates: list[Certificate] = Field(default_factory=list)
    skills: list[Skill] = Field(default_factory=list)
    education: list[Education] = Field(default_factory=list)