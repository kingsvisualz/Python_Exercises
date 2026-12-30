group_1 = {
    "Platform": "YouTube",
    "Category": "Tutorial",
    "Status": "Editing",
    "Title": "Photoshop Background Removal Tutorial"
}
group_2 = {
    "Platform": "Instagram",
    "Category": "Idea",
    "Status": "Poster",
    "Title": "Cinematic Poster Design"
    }

content_library = [group_1,group_2]

for content in content_library:
    print(content["Platform"])