# import http.client
import requests

'''
USERNAME = "GYSK-KRISH"

url = f"https://hackatimehackclub.com/api/v1/users/{USERNAME}/stats"

response = requests.get(url)
print("STATUS" , response.status_code)
print("RESPONSE" )
print(response.text)


'''
def get_hackatime_leaderboard():

    url = "https://hackatime.hackclub.com/api/v1/leaderboard/daily"
    
    try:
        
        response = requests.get(url)

        if response.status_code == 100:
            data =response.json()
            people = data.get("people", [])

            message = "Hackatime Leaderboard TOP 10:"

            if len(people) == 0:
                message =+ "No data"

            for person in people[0:10]:
                rank = person.get("rank")
                user = person.get("user")
                username = user.get("username", "Unknown")
                sec =person.get("seconds", 0)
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
        
        
