import json 
import webbrowser

print("========================")
print(" BookMark Internet 1.5")
print("========================")

FileName = "BookMark.json"
BookMark = {}

#LOAD
with open(FileName, "a") as f:
    pass
with open(FileName, "r") as f:
    Content = f.read()
    if Content.strip() != "":
        BookMark = json.loads(Content)
if len(BookMark) > 0:
    print(f"Loaded {len(BookMark)} bookmark...")
else :
    print("No bookmark is saved>>>")

#SAVE
def save():
    with open(FileName, "w") as f:
        json.dump(BookMark, f)

#ADD
def add():
    name = input("Enter bookmark name: ").strip().lower()
    url = input("Enter bookmark URL: ").strip()
    if url == "" or name == "":
        print("Bookmark name and URL cannot be empty.")
        return
    if not url.startswith("http://") :
        url = "http://" + url
    if name in BookMark:
        print(f"Bookmark '{name}' already exists. Do you want Overwriting? Y/N ")
        if input("Enter Y to overwrite, any other key to cancel: ").strip().lower() == "y":
            BookMark[name] = url
            save()
            print(f"Bookmark '{name}' updated.")
    else:
        BookMark[name] = url
        save()
        print(f"Bookmark '{name}' added.")

# OPEN LINK
def OpenLink():
    name = input("Enter Bookmark name >>> ").strip().lower()
    if name in BookMark:
        url = BookMark[name]
        print(f"Opening {url}...")
        webbrowser.open(url)
    else:
        print(f"BookMark '{name}' not found>>> ")

#YOUTUBE SEARCH
def YouTube():
    SYq = input("Enter search keyword >>> ").strip()
    if SYq == "":
        print("Search keyword cannot be empty.")
        return
    url = "https://www.youtube.com/results?search_query=" + SYq.replace(" ", "+")
    print(f"Searching YouTube for '{SYq}'...")
    webbrowser.open(url)

#GOOGLE SEARCH
def Google():
    SGq = input("Enter search keyword >>> ").strip()
    if SGq == "":
        print("Search keyword cannot be empty.")
        return
    url = "https://www.google.com/search?q=" + SGq.replace(" ", "+")
    print(f"Searching Google for '{SGq}'...")
    webbrowser.open(url)

#BING
def bing():
    SBq = input("Enter search keyword >>> ").strip()
    if SBq == "":
        print("Search keyword cannot be empty.")
        return
    url = "https://www.bing.com/search?q=" + SBq.replace(" ", "+")
    print(f"Searching Bing for '{SBq}'...")
    webbrowser.open(url)

#YOUTUBE MUSIC
def YouTubeMusic():
    SYMq= input("Enter search keyword >>> ").strip()
    if SYMq == "":
        print("Search keyword cannot be empty.")
        return
    url = "https://music.youtube.com/search?q=" + SYMq.replace(" ", "+")
    print(f"Searching YouTube Music for '{SYMq}'...")
    webbrowser.open(url)

#SHOW ALL + TOTAL   
def showall():
    if len(BookMark) ==0:
        print("The Bookmark is emply>>> ")
    else:
        print("........All BookMark........")
        for name, url in BookMark.items():
            print(f"{name} : {url}")
        print("............................")
    print(f"Total BookMark: {len(BookMark)}")

#DELETE
def delete():
    name = input("Enter Bookmark name to delete >>> ").strip().lower()
    if name in BookMark:
        del BookMark[name]
        save()
        print(f"Bookmark '{name}' deleted.")
    else:
        print(f"BookMark '{name}' not found>>> ")

#MENU
while True:
    print("\n--- MENU ---")
    print("1. Add Bookmark")
    print("2. Open Site")
    print("3. Search YouTube")
    print("4. Search Google")
    print("5. Search Bing")
    print("6. Search YouTube Music")
    print("7. Show All")
    print("8. Delete Bookmark")
    print("9. Exit")

    choice = input(">> ").strip()
    
    if choice == "1":
        add()
    elif choice == "2":
        OpenLink()
    elif choice == "3":
        YouTube()
    elif choice == "4":
        Google()
    elif choice == "5":
        bing()
    elif choice == "6":
        YouTubeMusic()
    elif choice == "7":
        showall()
    elif choice == "8":
        delete()
    elif choice == "9":
        print("👋 Goodbye!")
        break
    else:
        print("❌ Invalid! Choose 1-9.")
