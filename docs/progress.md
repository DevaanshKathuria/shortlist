# Progress Log

## 2026-12-02

**Did:**
- Created the GitHub repo and starter project folder structure
- Created the docs folder and drafted the database schema (7 tables) with an ER diagram
- Started a README and this progress log

**Learned:**
- Revised relational schema design: splitting data into tables, linking with foreign keys, and when to copy data instead of pointing at it (for example, requirements saved with each AI run)

**Decisions made:**
- Store the AI's output and the recruiter's decision in separate tables, so an override never erases what the AI said
- Skip authentication for now

**Next:**
- Work out how a resume PDF becomes structured data (the resume parser)