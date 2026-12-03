titles = ["Hello", "Learning"]
titles.append("Launch")
print(titles[0])
print(titles[-1])
print(len(titles))

post = {"id":"p1", "title": "Hello"}
post["title"] = "Updated"
print(post["title"])
print(post.get("image_path"))
print("title" in post)

