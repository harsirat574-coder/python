books = []

def add(title, author):
    books.append({
        "title": title,
        "author": author
    })

def remove(title):
    for book in books:
        if book["title"] == title:
            books.remove(book)
            break
def search():
    for i in books:
        if i["title"]=="python":
            print("the item u have searched  is founded one and only ",i)
            break
    else:
            print("not found")
add("python", "james")
add("java", "john")
add("javascript", "rohan")
print(books)

# remove("python")
# print(books)

search()

 

def reset():
    global books
    books = []    

reset()
 

print("remaing elements ",books)