import os
import random

from flask import Flask, render_template, json, request, redirect, url_for

app = Flask(__name__)


def fetch_post_by_id(post_id):
    with open("static/data.json", "r+") as file:
        data = json.load(file)
        post = [post for post in data if post["id"] == post_id]
        res = post[0] if post else None
        return res

@app.route('/')
def index():
    json_data = open('static/data.json')
    blog_posts = json.load(json_data)
    return render_template('index.html', posts=blog_posts)

@app.route('/add', methods=['GET', 'POST'])
def add():
    if request.method == 'POST':
        title = request.form.get('title')
        author = request.form.get('author')
        content = request.form.get('content')
        new_post = {
            "id": random.randint(1, 9999),
            "title": title,
            "author": author,
            "content": content,
            "likes": 0,
        }

        with open("static/data.json", "r+") as file:
            data = json.load(file)
            data.append(new_post)
            file.seek(0)
            json.dump(data, file, indent=4)
        return redirect(url_for('index'))
    return render_template('add.html')

@app.route('/delete/<int:post_id>')
def delete(post_id):
    with open("static/data.json", "r+") as file, open("static/temp.json", "w+") as new_file:
        data = json.load(file)
        for post in data:
            if post["id"] == post_id:
                data.remove(post)
        json.dump(data, new_file, indent=4)
        os.replace("static/temp.json", "static/data.json")
    return redirect(url_for('index'))


@app.route('/update/<int:post_id>', methods=['GET', 'POST'])
def update(post_id):
    # Fetch the blog posts from the JSON file
    post = fetch_post_by_id(post_id)
    if post is None:
        # Post not found
        return "Post not found", 404

    if request.method == 'POST':
        title = request.form.get('title')
        author = request.form.get('author')
        content = request.form.get('content')
        new_post = {
            "id": post['id'],
            "title": title,
            "author": author,
            "content": content,
            "likes": post['likes'],
        }
        with open("static/data.json", "r+") as file, open("static/temp.json", "w+") as new_file:
            data = json.load(file)
            for idx, entry in enumerate(data):
                if entry["id"] == post_id:
                    data[idx] = new_post
            json.dump(data, new_file, indent=4)
            os.replace("static/temp.json", "static/data.json")
        return redirect(url_for('index'))

    # Else, it's a GET request
    # So display the update.html page
    return render_template('update.html', post=post)

@app.route('/like/<int:post_id>')
def like(post_id):
    # Fetch the blog posts from the JSON file
    post = fetch_post_by_id(post_id)
    if post is None:
        # Post not found
        return "Post not found", 404

    with open("static/data.json", "r+") as file, open("static/temp.json", "w+") as new_file:
        data = json.load(file)
        for idx, entry in enumerate(data):
            if entry["id"] == post_id:
                print(data[idx])
                data[idx]['likes'] += 1
        json.dump(data, new_file, indent=4)
        os.replace("static/temp.json", "static/data.json")
    return redirect(url_for('index'))

if __name__ == '__main__':
    app.run(host="0.0.0.0", port=5000, debug=True)