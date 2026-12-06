"""Flask Comment Board application for Programming Assignment 5."""

import csv
from datetime import datetime
from pathlib import Path

from flask import Flask, flash, redirect, render_template, request, session, url_for


APP_DIRECTORY = Path(__file__).resolve().parent
COMMENTS_FILE = APP_DIRECTORY / "comments.csv"

app = Flask(__name__)
# A fixed development key is sufficient for this local classroom application.
app.config["SECRET_KEY"] = "cop4045-comment-board-local-key"


def ensure_comments_file():
    """Create the CSV file and its header the first time the app runs."""
    if not COMMENTS_FILE.exists():
        with COMMENTS_FILE.open("w", newline="", encoding="utf-8") as csv_file:
            writer = csv.DictWriter(
                csv_file, fieldnames=["author", "timestamp", "comment", "hashtags"]
            )
            writer.writeheader()


def load_comments():
    """Return all saved comments, newest first."""
    ensure_comments_file()
    with COMMENTS_FILE.open(newline="", encoding="utf-8") as csv_file:
        comments = list(csv.DictReader(csv_file))
    return list(reversed(comments))


def save_comment(author, comment, hashtags):
    """Append one comment and its attributes to the local CSV database."""
    ensure_comments_file()
    with COMMENTS_FILE.open("a", newline="", encoding="utf-8") as csv_file:
        writer = csv.DictWriter(
            csv_file, fieldnames=["author", "timestamp", "comment", "hashtags"]
        )
        writer.writerow(
            {
                "author": author,
                "timestamp": datetime.now().strftime("%Y-%m-%d %I:%M %p"),
                "comment": comment,
                "hashtags": hashtags,
            }
        )


def matching_comments(author_query, item_query):
    """Find comments whose author and search words/hashtags match the query."""
    author_query = author_query.casefold().strip()
    search_items = item_query.casefold().split()
    results = []

    for entry in load_comments():
        author_matches = not author_query or author_query in entry["author"].casefold()
        searchable_text = f"{entry['comment']} {entry['hashtags']}".casefold()
        items_match = all(item in searchable_text for item in search_items)
        if author_matches and items_match:
            results.append(entry)
    return results


@app.route("/", methods=["GET", "POST"])
def comment_board():
    if request.method == "POST":
        author = request.form.get("author", "").strip()
        comment = request.form.get("comment", "").strip()
        hashtags = request.form.get("hashtags", "").strip()

        if not author:
            flash("Please enter your name before posting a comment.", "error")
        elif not comment:
            flash("Please enter a comment.", "error")
        else:
            session["author"] = author
            save_comment(author, comment, hashtags)
            flash("Your comment was posted.", "success")
            return redirect(url_for("comment_board"))

    return render_template(
        "comments.html", comments=load_comments(), author=session.get("author", "")
    )


@app.route("/search", methods=["GET"])
def search():
    author_query = request.args.get("author", "")
    item_query = request.args.get("items", "")
    searched = bool(author_query.strip() or item_query.strip())
    results = matching_comments(author_query, item_query) if searched else []
    return render_template(
        "search.html",
        comments=results,
        author_query=author_query,
        item_query=item_query,
        searched=searched,
    )


if __name__ == "__main__":
    app.run(debug=True)
