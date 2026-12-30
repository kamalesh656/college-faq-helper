# Design

## Flow
1. The browser sends the question to our Flask server.
2. The server checks it is not empty and not too long.
3. The server finds the best FAQ section by matching words.
4. No section found: reply "I do not know. Please contact the office."
5. Section found: ask the AI to answer using only that section.
6. AI not available: show the section text instead.

## Files
| File | One job |
| --- | --- |
| app.py | Web routes: page, API, health |
| service.py | Decides what to reply |
| faq.py | Reads the FAQ and finds a section |
| ai.py | Calls the AI model |
| limiter.py | Limits AI calls per minute |
| data/faq.md | The approved FAQ text |
| templates/index.html | The page |
| static/style.css | Colours and layout |
| tests/ | Automatic tests |

## Routes
| Route | Method | Gives |
| --- | --- | --- |
| / | GET, POST | The web page |
| /api/ask | POST | JSON: ok, answer, source, mode |
| /health | GET | JSON: status |

## Decisions
- Flask: small and easy to explain.
- Word matching, not a vector database: enough for a small FAQ.
- Key kept in an environment variable on the server.
- No database: the app stores no student data.

## Build route
(fill in)

Approved by: Mr. Kamal   Date: 2026-12-30
