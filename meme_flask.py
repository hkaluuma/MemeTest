from flask import Flask, render_template
import requests

app = Flask(__name__)
def get_meme():
    url = "https://meme-api.com/gimme"
    try:
        response = requests.get(url, timeout=5)
        response.raise_for_status()
        data = response.json()
        meme_large = data['preview'][-2]
        subreddit = data["subreddit"]
        return meme_large, subreddit
    except requests.exceptions.RequestException as e:
        print(f"API Error: {e}")
        return None, "Error loading meme"

@app.route('/')
def meme():
    meme_pic, subreddit = get_meme()
    if meme_pic is None:
        return f"<h1>Error: Could not fetch meme. Please try again.</h1>", 500
    return render_template('meme.html', meme_pic=meme_pic, subreddit=subreddit)

app.run(host="0.0.0.0", port=80)