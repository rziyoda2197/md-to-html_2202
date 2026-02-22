with open("input.md") as f:
    text = f.read()

html = text.replace("# ", "<h1>") \
           .replace("\n", "</h1>\n")

with open("output.html", "w") as f:
    f.write(html)

print("HTML yaratildi!")
