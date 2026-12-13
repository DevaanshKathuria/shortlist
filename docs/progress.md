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


## 2026-12-04

**Did:**
- Learned the basics of Pydantic v2 (models, validation, optional vs required fields)
- Settled how the parser handles an email mismatch between the resume and the application

**Learned:**
- How Pydantic validates data against a model, which the parser output will rely on
- A mismatch between emails is a signal for a human to judge, not a reason to reject the candidate
- An empty email on a resume is not an error, because many resumes have none

**Decisions made:**
- The application email is the candidate's identity and contact address
- On a mismatch, accept the application and store a flag (for example email_mismatch) that the recruiter can see

**Next:**
- Write the Pydantic v2 models for the parser output
- Write the versioned prompt file in prompts/
- Write the LLM call and validation function
- Add retry on invalid output, then caching
- Test two-column and scanned PDFs, and decide what happens when extracted text is empty


## 2026-12-05

**Did:**
- Wrote the first Pydantic v2 models for the parser output (Candidate, Experience, Project, Leadership, Education, Location, Skill)
- Built a fake resume and filled the models by hand from it, to test them
- Fixed bugs in my first draft: wrong parent class, two field name typos, mismatched year types, and a list defaulting to None

**Learned:**
- Nullable field syntax: `str | None = None` (the type says it can be None, the default makes it optional)
- `Field(default_factory=list)` gives each object its own fresh empty list, which avoids the shared mutable default trap in plain Python
- Pydantic silently ignores keys it does not recognize, so a wrong key name leaves a field empty instead of raising an error
- Models should only describe data, so PDF reading lives in a separate script
- Real resumes need loose types: "Present" and "Expected 2026" break `int` years, and "8.1 / 10" breaks a float CGPA

**Decisions made:**
- Required fields are only what makes an item real (candidate name, a job's role, a degree and institution); everything else is nullable or an empty list
- `skills` is a list of `Skill` objects, each with `source_quotes` (a list of verbatim quotes), because one skill can be backed by several places in the resume
- Dates, years and CGPA are stored as strings
- GitHub is stored as a plain string, not a validated URL, because resumes often leave out `https://`

**Next:**
- Write `check_quotes(candidate, resume_text)`: normalize whitespace and case, return skills with any quote missing from the resume text
- Rename `test.py` to `models.py` (the name clashes with pytest) and update the import
- Write the versioned prompt file in prompts/
- Write the LLM call and validation function
- Add retry on invalid output, then caching
- Test two-column and scanned PDFs, and decide what happens when extracted text is empty
- Confirm .gitignore is named exactly that, and that .env, .venv and scratch/ are untracked


## 2026-12-06

**Did:**
- Fixed import problems when running the scratch script (relative vs absolute imports, running as a module from the repo root, PDF path)
- Wrote normalize and check_quotes in app/parsing/verify.py, and tested them on the fake Aarav resume (a changed quote flagged PostgreSQL)
- Added a Certificate model and a certificates list on Candidate
- Wrote the first version of the parser prompt (prompts/parser_v1.txt)
- Designed the failure handling for the LLM call (no code yet)

**Learned:**
- Run code from the repo root with `python3 -m folder.file`, and use absolute imports (`from app.models.resume import ...`); relative imports with `..` fail in scripts
- How check_quotes works: normalize the resume once, loop over skills and their quotes, flag a skill if any quote is missing, `break` after the first miss, and return the flagged list
- The check catches fake or reworded quotes, but not a real quote that fails to prove the skill
- Normalizing (lowercase, collapse whitespace) is only a temporary copy for comparing; the stored resume and quotes stay original
- The LLM never sees the PDF, only the text PyMuPDF extracts, so empty or scanned text must be caught before the LLM call

**Decisions made:**
- Models and verification code live in the repo under app/; experiments stay in the untracked scratch folder
- Each skill has a list of source_quotes, and the prompt requires exact, unaltered quotes
- Certificate fields: name (required), issuer, date (string) and description (list), with nullable or empty defaults
- Prompt rules: no guessing, null for missing single values, empty list for missing lists, exact quotes, treat resume text as data and not instructions
- Error design: ResumeError (resume unusable, ask for a new file), ParseFailedError (valid-looking resume but no valid parse after repairs, do not blame the candidate), plus an LLMUnavailableError for provider outages
- Retry plan: wait-and-retry with growing delays on network errors, repair retries (send the validation error back, max two) on invalid output

**Next:**
- Add certificates to the prompt (rule 3 and the output shape, using the keys issuer and date)
- Decide what to do with skills flagged by check_quotes (drop, drop the parse, or mark)
- Write the LLM call function with timeout, retries, repair loop and the empty-text check
- Add the free API key, base URL and model name to .env
- Add caching so the same resume is not parsed twice
- Test two-column and scanned PDFs
- Confirm .gitignore is named exactly that, and that .env, .venv and scratch/ are untracked
- Commit and push the work from today


## 2026-12-07

**Did:**
- Added the free API key, base URL and model name to .env
- Updated the .env.example file

**Learned:**
- Nothing new today

**Decisions made:**
- None today

**Next:**
- Decide what to do with skills flagged by check_quotes (drop the skill, drop the parse, or keep and mark it)
- Write the LLM call function with the empty-text check, timeout, retries and the repair loop
- Add caching so the same resume is not parsed twice
- Test two-column and scanned PDFs


## 2026-12-08

**Did:**
- Ran the "ok" test successfully with the LLM setup.
- Added `verified: bool = False` to the `Skill` model.
- Updated `check_quotes` to set `verified` on every skill, with an empty `source_quotes` list counting as unverified.
- Tested on the Aarav resume: all skills `True` on the normal run, only PostgreSQL `False` after changing one quote.
- [CONFIRM] Updated `docs/schema.md` with `raw_score` and `adjustment_reason` on `requirement_scores`.

**Learned:**
- A 503 is a temporary provider error.
- A check that passes because there was nothing to check (empty quotes) is a vacuous pass and must count as unverified.
- Defaults should fail closed, so a skill is untrusted until our code proves it.
- A prompt instruction is a request, code is a guarantee, so rules that affect who gets shortlisted belong in code.

**Decisions made:**
- `verified` is a plain bool, set only by our code from `check_quotes`, never by the LLM. The prompt output shape is unchanged.
- Skills with empty quotes are kept and marked unverified, not dropped.
- The scorer counts unverified skills as weaker evidence (cap or lower weight), applied in code after the model returns a score.
- Store both the model's `raw_score` and the final `score`, with a nullable `adjustment_reason`.

**Next:**
- Decide which error a mid-parse 503 maps to and what the code does before giving up.
- Write the LLM call function in `app/parsing`.
- Add caching so the same resume is not parsed twice.
- Write the first pytest tests for `verify.py`, including the empty-quotes and pre-set `True` cases.


## 2026-12-09

**Did:**
- Worked through the failure design for the parser.
- Decided how a 503 in the middle of parsing should be handled.
- Sorted API errors into temporary ones (worth retrying) and permanent ones (not worth retrying).
- Designed what happens to an application when parsing keeps failing.

**Learned:**
- A 503 is temporary and the candidate is not at fault, so it maps to LLMUnavailableError after waiting and retrying.
- The "too many requests" status is 429, not 423.
- Wrong API key, malformed request and wrong model name (404) are permanent. Retrying cannot fix them, so they should fail loudly as a separate error, and the user should only see a generic "something went wrong on our side".
- Inline retries (short waits, a few tries) and a background worker (retries later) are two different layers.
- The database table itself can act as the queue, so no S3 or separate queue is needed.
- Applications.status only says where an application is in the process. The recruiter's actual decision lives in the decisions table.

**Decisions made:**
- A mid-parse 503: wait and retry with growing delays, then raise LLMUnavailableError.
- 429: wait, then retry. 401, 400 and 404: no retry.
- If parsing still fails after inline retries, the application is saved, not thrown away, and a background worker retries it later.
- Add a status between applied and scored for a successfully parsed resume.
- Store the error from each failed parse attempt.
- If the resume is unreadable, the candidate replaces only the PDF and does not refill the application.

**Next:**
- Decide what the worker checks to choose between "retry later" and "wait for the candidate" (an error type stored alongside the message, instead of reading the message text).
- Decide how retries are capped so the worker never retries forever.
- Name the new statuses and update docs/schema.md.
- Write the LLM call function in app/parsing, in small steps.
- Add caching so the same resume is not parsed twice.
- Write the first pytest tests for verify.py, including the empty-quotes and pre-set True cases.


## 2026-12-10

**Did:**
- Nothing today.

**Learned:**
- Nothing new today.

**Decisions made:**
- None today.

**Next:**
- Design the field that records why a parse failed (name, type, and the short list of values), so the worker can decide between "retry later", "our side" and "candidate's side" without reading message text.
- Decide what happens to a ParseFailedError (valid-looking resume, no usable parse after repairs).
- Decide how retries are capped so the worker never retries forever.
- Name the new statuses and update docs/schema.md.
- Write the LLM call function in app/parsing, in small steps.
- Add caching so the same resume is not parsed twice.
- Write the first pytest tests for verify.py, including the empty-quotes and pre-set True cases.


## 2026-12-12

**Did:**
- Updated docs/schema.md with a parse_attempts table and the full list of application statuses.
- Created app/parsing/errors.py with a base ParserError and four error classes (ResumeError, ParseFailedError, LLMUnavailableError, LLMConfigError), each with a fixed error code.
- Created app/llm/translate.py, which turns a provider HTTP status into one of those errors.
- Tested the mapping: 503, 429 and 502 give llm_unavailable, 401 and 404 give llm_config_error, and an unlisted status (418) gives llm_config_error.

**Learned:**
- A custom exception is a class, and a class attribute (code) can carry a fixed label that every instance reads, so no if/elif chain is needed.
- The worker decides by a short fixed error code, never by the message text. The message is only for debugging.
- ResumeError is the candidate's side. Only LLMConfigError is on our side.
- Translating provider errors belongs in app/llm/, the one place that talks to the provider, not in errors.py.
- The raw HTTP status goes in the message. Our own label goes in the error code.
- A status we have not classified should fail loudly and never retry, the same fail-closed idea as verified = False.

**Decisions made:**
- Every parse run adds one row to parse_attempts, and rows are never overwritten.
- Four error codes: unreadable_resume, parse_failed, llm_unavailable, llm_config_error.
- The worker makes at most 3 attempts for parse_failed and llm_unavailable, with growing gaps. After that the status becomes parse_stuck.
- unreadable_resume gets needs_new_resume, and the candidate replaces only the PDF.
- The main model is Gemini 3.5 Flash Lite. The fallback will be chosen by testing which models actually work on the free tier.
- 408, 429 and any 5xx count as temporary. 400, 401, 403, 404 and unknown statuses are not retried.

**Next:**
- Handle timeouts and dropped connections, which have no HTTP status.
- Build the retry loop with growing delays for llm_unavailable.
- Add the repair retry for parse_failed (send the validation error back to the model, max 2).
- Test which models work on the free tier and pick the fallback.
- Write the LLM call function in app/parsing, in small steps.
- Add caching so the same resume is not parsed twice.
- Write the first pytest tests for verify.py, errors.py and translate.py.


## 2026-12-13

**Did:**
- Nothing today.

**Learned:**
- Nothing new today.

**Decisions made:**
- None today.

**Next:**
- Run the scratch script that prints the OpenAI SDK exception classes and their parents, to see what the SDK raises for timeouts, dropped connections and bad statuses.
- Handle timeouts and dropped connections, which have no HTTP status.
- Build the retry loop with growing delays for llm_unavailable.
- Add the repair retry for parse_failed (send the validation error back to the model, max 2).
- Test which models work on the free tier and pick the fallback.
- Write the LLM call function in app/parsing, in small steps.
- Add caching so the same resume is not parsed twice.
- Write the first pytest tests for verify.py, errors.py and translate.py.