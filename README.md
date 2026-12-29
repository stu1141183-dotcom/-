# Fire Lion Rush

An English-language, 18-second festival-inspired browser game for a school presentation.

## Run locally

1. Install Python 3.10 or newer.
2. Open a terminal in this folder.
3. Run `python -m pip install -r requirements.txt`.
4. Run `python -m streamlit run app.py`.

Alternatively, open game.html directly in a browser to play without Python.

## Deploy on Streamlit Community Cloud

1. Create a new GitHub repository, separate from other apps.
2. Upload app.py, game.html, requirements.txt, README.md and optionally the .streamlit/config.toml file to its root.
3. Sign into https://share.streamlit.io with GitHub.
4. Select Create app, then select the repository and branch.
5. Set the main file path to app.py, choose an available app URL, and deploy.
6. Share the resulting Streamlit URL with your classmates.

## Game controls

- Welcome the Lion: match the left/right arrow prompts.
- Carry the Lion: follow the glowing lantern in the procession.
- Make a Wish: press Space or tap BLESS when the marker enters the green zone.
- Each cue accepts one action. Holding a key does not add points.
- The last stage is followed by a short ceremonial fire animation and a random English exam blessing.
- The leaderboard is stored locally in the browser when storage is allowed, with an in-memory fallback. It is not shared across devices.
- The game runs entirely in the browser, in a Streamlit HTML component. No external game libraries or media downloads are required.
- The game art, scoring and blessings are original creative interpretations, not official festival activities.
