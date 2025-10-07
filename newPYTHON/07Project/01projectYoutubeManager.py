import json

def load_data():
    try:
        with open('youtube.txt','r') as file:
            return json.load(file)
    except FileNotFoundError:
        return []

def save_data_helper(videos):
    with open('youtube.txt','w') as file:
        json.dump(videos,file)

def list_all_videos(videos):
    print("\n")
    print("*"*70)
    for index,video in enumerate(videos,start=1):
        print(f"{index}.{video['name']},duration {video['time']}")

def add_videos(videos):
    name=input("Enter video name: ")
    time=input("Enter video duration: ")
    videos.append({'name':name,'time':time})
    save_data_helper(videos)

def  update_videos(videos):
    list_all_videos(videos)
    index=int(input("Enter the video number to update:"))
    if 1 <= index <= len(videos):
        name=input("Enter the new video name:")
        time=input("Enter the new video duration:")
        videos[index-1]={'name':name,'time':time}
        save_data_helper(videos)

    else:
        print("Invalid input index")    

def delete_videos(videos):
    list_all_videos(videos)
    index=int(input("Enter the video number to delete:"))
    if 1<=index<=len(videos):
        del videos[index-1]
        save_data_helper(videos)
        print("DELETED SUCCESSFULLY")
    else:
        print("Invalid input")

def main():
    videos=load_data()
    while True:
        print("\n Youtube manager | Choose an option")
        print("1. List all youtube videos")
        print("2. Add a youtube video")
        print("3. Update a youtube video")
        print("4. Delete a youtube video")
        print("5. Exit the app")

        choice=input("Enter your choice: ")
        print(videos)
        

        match choice:
            case '1':
                list_all_videos(videos)
                videos=load_data()
            case '2':
                add_videos(videos)   
                videos=load_data()
            case '3':
                update_videos(videos)  
                videos=load_data()
            case '4':
                delete_videos(videos)
                videos=load_data()
            case '5':
                break   

            case _:
                print("Invalid choice")        

if(__name__=="__main__"):
    main()

