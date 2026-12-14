# Search notes

The user finds notes by title or text and distinguishes "no matches" from "search unavailable".

## Sub-functions
- `search-hits`: matches in title and text
- `search-empty`: empty state without matches
- `search-cli`: the same matches in the terminal

## Ways there (user view)
- "Search" button in the toolbar
- `/` key outside an input field
- `notes search <term>` in the terminal

## Operate
Precondition: the app runs with a throwaway data directory, note "Quarterly plan" with text "Budget draft" has been created.

| Action | Command | Expected |
|---|---|---|
| Open search | click on role `button`, name "Search" | dialog with focused search field |
| Text match | type "Budget" | "Quarterly plan" in the list |
| No match | type "Volcano" | status "No notes found" |
| CLI | `notes search Budget --format json` | exit 0, one object "Quarterly plan" |

Evidence: screenshot and ARIA snapshot of the result list, CLI output with exit code.

## Pitfalls
- `/` in the editor types the character instead of opening the search.
- Wait for the list or empty state, not for a fixed time.
