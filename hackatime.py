# import http.client
import requests

USERNAME = ["GYSK-KRISH", "AkshatPaji","solstar.ansh","Tung Tung Tung Sahir","elinapande08","Mexi","hiiii","Hesitant","AbhinavGupta","_Saatvik","Real-panda"]

def get_hackatime_leaderboard():

    url = "https://hackatime.hackclub.com/api/v1/leaderboard/daily"
    
    try:
        
        response = requests.get(url , timeout=20)

        if response.status_code == 200:
            data =response.json()
            print("DATA:", data.keys())
            
            people = data.get("entries", [])

            message = "Hackatime Leaderboard TOP 10:"

            if len(people) == 0:
                message += " No data"

            for person in people[0:10]:
                rank = person.get("rank")
                user = person.get("user")
                username = user.get("username", "Unknown")
                sec = data.get("data", {}).get("total_seconds", 0)
                hours= int(sec / 3600)
                minutes = int((sec % 3600) / 60)
                
                
                message += f"*MEOWW :cat-heart: hi {username} or {user} your are rank!!!:{rank} Time: {hours}h {minutes}min"

            return message
        else:

            return "try again later!!!!!!!"

    
    except requests.exceptions.RequestException as error:
        print("ERROR:", error)
        return "failed 1"

    except ValueError as error:
        print("JSON ERROR:", error)
        return "failed 2"


def get_top_proje(username):

    url = f"https://hackatime.hackclub.com/api/v1/users/{username}/projects/details"

    try:
        response = requests.get(url, timeout=20)

        if response.status_code == 200:
            data = response.json()
            proj = data.get("projects", [])
            proj.sort(
                key=lambda project: project.get("total_seconds", 0),
                reverse=True
            )

            message = ""

            for project in proj[0:3]:
                name = project.get("name", "Unknown")
                sec = project.get("total_seconds", 0)
                hours = sec // 3600
                min = (sec % 3600) // 60

                message += f" -  {name} —> {hours}h {min}min\n"

            if len(proj) == 0:
                message = "no proj"

            return message

        return "no proj"

    except requests.exceptions.RequestException as error:
        print("PROJ ERROR:", error)
        return "no proj"



def get_top_user_ranking():
    leaderboard = []

    for username in USERNAME:
        url = f"https://hackatime.hackclub.com/api/v1/users/{username}/stats"

        try:
            response = requests.get(url, timeout=20)

            if response.status_code == 200:
                data = response.json()
                sec = data.get("data", {}).get("total_seconds", 0)

                leaderboard.append({
                    "username": username,
                    "sec" : int(sec)
                })

            else:
                print(username," fail or private account")

        except requests.exceptions.RequestException as error:
            print("ERROR for", username, ":", error)

    
    leaderboard.sort(
        key=lambda person: person["sec"],
        reverse=True
    )

    message = ":yayayayayay::cat-wave:  TOP 5 code meowwwwers :yayayayayay::cat-wave: :\n"
    
    for rank, person in enumerate(leaderboard[0:5], start=1):
        username = person["username"]
        
        seconds = person["sec"] 
        hours = seconds // 3600
        minutes = (seconds % 3600) // 60
        
        message += f"{rank}. {username} \n"
        message += f"  :cat-woah:  Time: {hours}h {minutes}min :cat-woah: \n "
        message += f"  :cat-music:  Top Projects: \n"
        message += f" {get_top_proje(username)} \n"

    if len(leaderboard) == 0:
        message += "No data"

    return message

if __name__ == "__main__":
    print(get_top_user_ranking())