# Christmas Escape Game — Flask templates

## Files
- `templates/base.html` — shared layout and stylesheet/script imports
- `templates/index.html` — start screen
- `templates/game.html` — countdown and four-letter input
- `templates/success.html` — “You saved Christmas” screen
- `static/style.css` — all page styling
- `static/game.js` — countdown and input formatting

## Expected Flask endpoints
The templates currently expect these endpoint names:
- `index` — renders `index.html`
- `game` — renders `game.html`
- `check_code` — receives the form POST from `game.html`
- `success` — renders `success.html` after a correct code

Change the `url_for(...)` endpoint names if your Flask routes use different names.

## Values used by `game.html`
Optional template variables:
- `deadline`: an ISO-8601 timestamp for the countdown deadline, e.g. `2026-12-13T21:00:00+01:00`. Recommended, because it survives page refreshes when the backend keeps the same deadline.
- `remaining_seconds`: remaining time in seconds. Defaults to 600 if omitted. If you only pass this value, refreshing the page restarts the browser-side timer from that value.
- `error`: optional error message displayed above the input.

The form submits a POST field named `combination`. The browser enforces four letters, but validate the code and the deadline on the server too. The JavaScript countdown is visual only; the backend should be authoritative about whether time has expired.

## Minimal route shape (adapt to your own backend)
```python
@app.get("/")
def index():
    return render_template("index.html")

@app.get("/game")
def game():
    return render_template("game.html", deadline=session_deadline)

@app.post("/check-code")
def check_code():
    code = request.form.get("combination", "").upper()
    # Validate code and timer here.
    if code == YOUR_CODE and not expired:
        return redirect(url_for("success"))
    return render_template("game.html", deadline=session_deadline,
                           error="That combination is not correct.")

@app.get("/success")
def success():
    return render_template("success.html")
```
