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


## 2026-12-03

**Did:**
- Designed the resume parser's JSON output: single values for one-per-candidate fields (name, phone, etc), lists for anything that repeats (experience, skills, projects, leadership, certificates)
- Worked out how to catch invented data: each skill carries a source_quote, and code checks that the quote appears in the raw PDF text
- Worked out how the parser handles multiple emails
- No code written today, design only

**Learned:**
- Why parsing and scoring stay separate: parsing only writes structured resume data, scoring compares it to a job
- Verifying model output with cheap string checks (normalize whitespace and case first) instead of trusting it
- The quote check catches invented skills but does not stop prompt injection

**Decisions made:**
- Missing data: empty list for list fields, null for single values (an empty string looks like a real value)
- Evidence for a claim lives next to it as a source_quote copied from the resume
- Prompt injection defense: the parser outputs structured fields only and never scores, so injected text has nothing to inflate at this stage
- Emails: the parser returns all emails it finds (emails_found), the application email is the candidate's identity, and code flags a mismatch

**Next:**
- Write the Pydantic v2 models for the parser output
- Write the versioned prompt file in prompts/
- Write the LLM call and validation function
- Add retry on invalid output, then caching
- Test two-column and scanned PDFs, and decide what happens when extracted text is empty