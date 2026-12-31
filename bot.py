import os
import random
import re 
import time 
import threading
from dotenv import load_dotenv
from slack_bolt import App
from slack_bolt.adapter.socket_mode import SocketModeHandler
from datetime import datetime, timedelta , timezone
from zoneinfo import ZoneInfo
from slack_sdk.errors import SlackApiError
from hackatime import get_top_user_ranking

load_dotenv()

app = App(token=os.environ.get("SLACK_BOT_TOKEN"))

ID = ["U0A8AA05GMC","U0AS3UCTVKK","U0ANSBEJBC7","U0C5YJG8XM4","U0BQKQB35H7","U0BQ28AQERX","U0C069E962C","U094GGXQ03A","U09ECB3B38T","U0B7B1NM8P3"]
SEPICAL_ID = ["U01PJ08PR7S" ]
SEPICALNAME_WORD = [ "santa" ,"josias","josias aurel"]
HELP_ID = ["F0CRG6AF00Z"]
MAIN_CHANNEL_ID = ["C0CS8FW2UJC"]
BULLETIN_ID = ["C0CKT7C6NTW"]
BOT_ID = app.client.auth_test()["user_id"]
GREETING_WORDS = ["hi", "hii","elloo","elloooo","ellooo","hi <@{BOT_ID}>","hello","hello <@{BOT_ID}> ","hey","heyy","heyyy","heyyyy","heyyyyy","heyyyyyy","heyyyyyyy","heyyyyyyyy","heyyyyyyyyy","helow"]
MEOW_WORDS = ["meow :cat-heart: ", "meow", "meowww", ":cat-heart: meowwww", "meow :cat-heart: meow", ":cat-heart: meow meoww", "meow meowww :cat-heart:","meoww","meowwwww","meoww <@{BOT_ID}>","meowww <@{BOT_ID}>","meowwwww <@{BOT_ID}>"]
GM_WORDS = ["good morning","gmm","gmmm","gm","good morning <@{BOT_ID}>"]
GN_WORDS = ["gn","gnnn","gnn","good night","good night <@{BOT_ID}>"]
HELP_WORDS = ["help", "help me", "need help", "anyone help", "support","how many "]
BAD_WORDS = ["wtf","fu_k","fuck","f_ck","f_u_c_k","fucking","bitch","asshole","wf","bad"]
OK_WORDS = ["ok","okk","oko","ookk","okay","okkk","okkkk","okkkkk","okkkkkk","okkkkkkk","okkkkkkkk","okieeee","okieee","okiee","okie","okiee <@{BOT_ID}>","okie <@{BOT_ID}>"]
THANKS_WORDS = ["thanks","thank you","thankyou","thank u","thank u so much","thank you so much","thanks a lot","thanks alot", "tk","ty" ]
GOODBYE_WORDS = ["bye","goodbye","see you","see ya","see u","see you later","see ya later","see u later","bye bye",]
THANKS_REACTION= ["cat-heart","hedgehog-love","smirky","heart", "cat-music","blob_bounce", "cat-sip","cat_blob", "cat-wave","cat-woah"]
GOODBYE_REACTION = [ "cat-heart", "hedgehog-love", "cat-wave" ,"cat_blob","byee","anya-sad","agahi","lulu-jumping-on-the-bed","an2","uuh"]
YES_WORDS = ["yes","yess","yep","yea","yeah","yup","ye","ya","yah"]
NO_WORDS = ["no","nope","nah","nay","nuh","noo","nooo","noooo"]
CHRISTMAS_WORDS = ["christmas","merry christmas","happy christmas","hohohoho","hohoho","hoho",]
CHRISTMAS_REACTION =[ "evergreen_tree","christmassy","christmas-cat","christmasparrot" , "advent-hat" , "advent-mint","advent-tree","advent-snowman","advent-cookie","advent-bow","advent-gift"]
HIMOW_WORDS = ["who are you" , "what can u do ", "what can you do", "himow", "himoww","who wre u",]
HIMOW_REACTION = ["cat-heart","cat-wave","cat-woah","cat-music","cat-sip","cat_blob","kitty-dance", "himow"]
HIMOW_REPLY = ["I am HIMOW CAT :cat-heart" , "I am HIMOW cat i like meowwww to much :cat-heart:"]
SORRY_WORD = ["soory" ,"sorry","im so sorry" ,"idk", "idont know", "i dont know"]
SORRY_REACTION=["thumbsup-dino","christmassy","kitty-shrug","kitty-dab"]
SORRY_REPLY=["no problem :sob-wx:","its okay","nw :sob-wx:","no worries","no no dw :sob-wx:", "dw","dont worry about it","its alright","its ok","its no problem","its all good"]
SHUTUP_WORDS = ["stop","stopp","stooop","keep quiet","shut up","shutup","stay away","leave me alone","dont talk to me","dont pinned me","dont ping me","dont ping me again"]
SHUTUP_REACTION = ["heavysob","cryign" ,"cry-wx","cryin-anim","cry-wx-67","hu-cry","pls","ok-cry","cryign-ethmarks","ghost-cryin-anim","sobloud_cry", "godot-cry", "pepo-cry", "pig-cry"]
LEADERBOARD_WORDS = ["top","leaderboard","top users","top user","top 5", "hackatime"]
MUHE_WORDS = ["Muheheh","Muhe","muhehehe","muhehe","muhe","Muhehe","muheheh","muhehehh","muhehehhh","muhehehhhh","muheheheh","muhehehehe"]
MUHE_REACTION = ["muhehe","cool-"]
YAY_WORDS = ["yay","yay","yayy","yayy","yayyy","yayyyy","yayyyyy","yayyyyyy","yayyyyyyy","yayayayayayayaya","yayayayay","yayayay","yayayayaya","yayayayayayay","yayayayayayay"]
YAY_REACTION = ["yay2","yay-anya" ,"yay-cat"]
THANK_HIMOW_WORDS = ["thanks himow","himow u are so nice","himow love  u","thank you himow","thankyou himow","thank u himow","thank u so much himow","thank you so much himow","thanks a lot himow","thanks alot himow", "tk himow","ty himow", "love u himow","love you himow","luv u himow","luv you himow <@{BOT_ID}>" ,"<@{BOT_ID}>" ]
THANK_HIMOW_REACTION= ["cat-heart","hedgehog-love","heart", "cat-music","blob_bounce","cat_blob", "cat-wave","cat-woah"]
THANK_HIMOW_REPLY = ["MEOWWW :cat-heart: my ple " , "MEOWWW :cat-heart:" ,"MEOWWW :cat-heart: your welcome" ]
BLOB_WORDS = ["blob","blobcat"]
BLOB_REACTION = ["cat-heart" ,"marineblob","funblob","blob-yay","yay2","yaaaaaaay"]
BLOB_REPLY = ["MEOWWW  :cat-heart: HIMOW *X* blob","WE BOTH ARE BFF :marineblob: *X* :cat-heart:","MEOWWW :cat-heart: blob is my best friend :marineblob: *X* :cat-heart:","WE BOTH ARE BFF :funblob: *X* :cat-heart:","MEOWWW :cat-heart: blob is my best friend :funblob: *X* :cat-heart:"]
DM_WORD = ["dm","dm me","dm me please","dm me plz", "message me"]
COUNTDOWN_WORDS = ["countdown","new year countdown","time left"]
MEOW_COUNT = ["meow rank", "meow ranking", "cat rank"]
HIMOW_COUNT = ["himow rank", "himow ranking"]
ZONE = {
    "UTC": "UTC",
    "EST": "America/New_York",
    "PST": "America/Los_Angeles",
    "GMT": "Europe/London",
    "CHINA": "Asia/Shanghai",
    "SA": "Africa/Johannesburg",
    "DUBAI": "Asia/Dubai",
    "IST": "Asia/Kolkata",
    "TORONTO": "America/Toronto",
    "VANCOUVER": "America/Vancouver",
    "CALGARY": "America/Edmonton",
    "WINNIPEG": "America/Winnipeg",
    "HALIFAX": "America/Halifax",
    "ST_JOHNS": "America/St_Johns",
    "JAPAN": "Asia/Tokyo",
    "KOREA": "Asia/Seoul",
    "SINGAPORE": "Asia/Singapore",
    "NEW_YORK": "America/New_York"
}
meow_count = {}
himow_count = {}

THREAD_REPLY_COUNT = {}

def reply_limit(user, thread, say):
    key= (user, thread)

    count = THREAD_REPLY_COUNT.get(key, 0) 
    if count >= 5:
        say(
            text=f"MEOWWWWW :catman: DONT SPAM <@{user}>! I WILL BE ANGRY :cat-gun::cat-gun-xmas::cat-gun-christmas::cat-guns:",
            thread_ts=thread
        )
        return False
    THREAD_REPLY_COUNT[key] = count + 1
    return True

def add_random_reaction(channel, ts, reaction_list):
    emojis = reaction_list.copy()
    random.shuffle(emojis)
    for emoji in emojis:
        try:
            app.client.reactions_add(channel=channel, timestamp=ts, name=emoji)
            break
        except SlackApiError as error:
            print(f"EMOJI SKIPPED ({emoji}):", error.response["error"])
            continue 

def convert_time(time_ , input , output):
    input = ZONE[input]
    output = ZONE[output]
    time = datetime.strptime(time_, "%H:%M")
    today = datetime.now(ZoneInfo(input)).date()

    time = time.replace(
        month=today.month,
        day=today.day,
        tzinfo=ZoneInfo(input)
    )
    convert = time.astimezone(ZoneInfo(output))

    return convert.strftime("%H:%M")

#mention 
@app.event("message")
def on_message(event, say):

    if event.get("bot_id") or event.get("subtype"):
        return

    text = event.get("text", "")
    lcase = text.lower().strip()
    bot_tag = lcase.replace(f"<@{BOT_ID.lower()}>", "").strip()
    clean_text = re.sub(r"[^\w\s]", " ", bot_tag).strip()
    x = clean_text.split()
    user = event.get("user")
    thread = event.get("thread_ts") or event.get("ts")
    channel = event.get("channel")


    if user:
        if re.search(r"\bmeow+\b",  clean_text):
            meow_count[user] = meow_count.get(user, 0) + 1

            
        if re.search(r"\bhimow+\b", clean_text):
            himow_count[user] = himow_count.get(user, 0) + 1



    #NEW YEAR COUNTDOWN 
    if clean_text  in COUNTDOWN_WORDS:
        now = datetime.now(timezone.utc)
        new_year = datetime(now.year + 1, 1, 1, tzinfo=timezone.utc)
        time_left = new_year - now

        if time_left.total_seconds() <= 0:
            say(
                text=f"MEOWWW :partyblob::yay-cat: :cat-heart: *HAPPY NEW YEAR* :cat-heart::partyblob::yay-cat: ",
            )
            return

        hours = int(time_left.seconds // 3600)
        min = int(time_left.seconds // 60 % 60)
        sec = int(time_left.seconds % 60)

        say(
            text = f":yay-cat: <@{user}> ONLY {hours}h :{min}min :{sec}sec LEFT UNTIL 2027!!!!!! :yay-cat: :cat-heart:"
        )
        return
    
    # NEW YEAR REPLY
    if re.search(r"\bnew\s+year\b", clean_text):
        say(
            text=":cat-heart: :partyblob::yay-cat: *HAPPY NEW YEAR 2027* :partyblob::yay-cat: :cat-heart:",
            thread_ts=thread
        )
        return
#hjhuggfdfhdhfd

    #time 
    if "convert" in lcase and " to " in lcase:
        words = lcase.split()
        if len(words) == 5:
            time_ = words[1]
            input = words[2].upper()
            output = words[4].upper()

            user_time = convert_time(time_, input, output)
            say(
                text=f"MEOWWW :cat-heart: hey <@{user}> the time in {output} is {user_time} :cat-heart: ",
                thread_ts=thread
            )
            return

#sepecial mention
    if any(f"<@{uid}>" in text for uid in SEPICAL_ID) or any(word in clean_text for word in SEPICALNAME_WORD):
        say(
            text=f"MEOWWWWW :cat-heart: I am going to meet soon with *@/josias* and you know all him as SANTA :santa: :cat-heart:  ",
            thread_ts=thread
        ) 

        app.client.reactions_add(
                    channel=event.get("channel"),
                    timestamp=event.get("ts"),
                    name="santa"
                )
        return

#hackatime
    if clean_text in LEADERBOARD_WORDS:
        leaderboard = get_top_user_ranking()

        say(
            text=leaderboard,
            thread_ts=thread
        )

        app.client.reactions_add(
            channel=event.get("channel"),
            timestamp=event.get("ts"),
            name="wowsers"
        )
        return


    ##if not reply_limit(user, thread):
    ##    return


    # Bad words
    if any(word in clean_text.split() for word in BAD_WORDS):
        say(
            text=f"MEOWWW! Hey <@{user}>, don't use bad words in this channel! Be nice or the cat will be angry! :cat-gun:",
            thread_ts=thread
        )
        return

    # Mention
    if any(f"<@{uid}>" in text for uid in ID):
        '''say(
            text=f" <@{user}>:cool-: Please allow me a moment to prepare a response.... I will get back to you its shorty!!!!! :cat-heart: ",
            thread_ts=thread
        )''' 

        app.client.reactions_add(
                    channel=event.get("channel"),
                    timestamp=event.get("ts"),
                    name="cat_typing"
                )
        return

    # Greeting
    if clean_text in GREETING_WORDS:
        say(
            text=f"MEOWWW :cat-heart: Hello <@{user}>! Welcome to  <#{channel}>!!  I am HIMOW CAT you want to pet me then say meowww",
            thread_ts=thread
        )
        return

    # Good morning
    if clean_text in GM_WORDS:
        say(
            text=f"MEOWWW :cat-heart: Good morning :sunrise: ",
            thread_ts=thread
        )
        return

    # Good night
    if clean_text in GN_WORDS:
        say(
            text=f"MEOWWW :cat-heart: Good night :goodnight: :sleep: ",
            thread_ts=thread
        )
        return

    #help
    if any(word in lcase for word in HELP_WORDS):
        say(
            #text=f"MEOWWW :cat-heart: <@{user}> Need help then ask in <#{HELP_ID}> if not need any help then you can cat meowww :cat-heart: ",
            text=f"MEOWWW :cat-heart: <@{user}> if you meowww :cat-heart: someone help u ",
            thread_ts=thread
        )
        return

        
    # Meow
    if clean_text in MEOW_WORDS:

        if not reply_limit(user, thread, say):
            return
        say(
            text=f"MEOWWW :cat-heart:  <@{user}> ",
            thread_ts=thread
        )
        return

    # ok
    if any(word in clean_text.split() for word in OK_WORDS):
        #print("1")

        app.client.reactions_add(
            channel=event.get("channel"),
            timestamp=event.get("ts"),
            name="oke"
        )
        return
    
    #thanks
    if any(re.search(r"\b" + re.escape(word) + r"\b", clean_text) for word in THANKS_WORDS):
        add_random_reaction(
            event.get("channel"), 
            event.get("ts"), 
            THANKS_REACTION)

    if clean_text in THANKS_WORDS:
            say(
                text=f"MEOWWW :cat-heart: my ple ",
                thread_ts=thread
            )
            return
    
    #goodbye 
    if any(re.search(r"\b" + re.escape(word) + r"\b", clean_text) for word in GOODBYE_WORDS):
        add_random_reaction(
            event.get("channel"),
            event.get("ts"),
            GOODBYE_REACTION
        )
        return

    #christmas
    if any(re.search(r"\b" + re.escape(word) + r"\b", clean_text) for word in CHRISTMAS_WORDS):
        add_random_reaction(
            event.get("channel"),
            event.get("ts"),
            CHRISTMAS_REACTION
        )
        return


    #himow
    if any(re.search(r"\b" + re.escape(word) + r"\b", clean_text) for word in HIMOW_WORDS):
        add_random_reaction(
            event.get("channel"),
            event.get("ts"),
            HIMOW_REACTION
        )
        """
        say(
            text=f"MEOWWW :cat-heart: <@{user}> I am HIMOW CAT :cat-heart: ",
            thread_ts=thread
        )"""
        return

    #sorry
    if any(re.search(r"\b" + re.escape(word) + r"\b", clean_text) for word in SORRY_WORD):
        add_random_reaction(
            event.get("channel"),
            event.get("ts"),
            SORRY_REACTION
        )
        '''
        say(
            text=f"MEOWWW :cat-heart: <@{user}> {random.choice(SORRY_REPLY)}",
            thread_ts=thread
        )'''
        return

    #shutup
    if any(re.search(r"\b" + re.escape(word) + r"\b", clean_text) for word in SHUTUP_WORDS):
        add_random_reaction(
            event.get("channel"),
            event.get("ts"),
            SHUTUP_REACTION
        )
        return
    
    #muhe
    if any(re.search(r"\b"+ re.escape(word) + r"\b", clean_text) for word in MUHE_WORDS):
        add_random_reaction(
            event.get("channel"),
            event.get("ts"),
            MUHE_REACTION
        )
        return

    #yay 
    if any(re.search(r"\b"+ re.escape(word) + r"\b", clean_text) for word in YAY_WORDS):
        add_random_reaction(
            event.get("channel"),
            event.get("ts"),
            YAY_REACTION
        )
        return

    # thank himow
    if any(re.search(r"\b"+ re.escape(word) + r"\b", clean_text) for word in THANK_HIMOW_WORDS):
        add_random_reaction(
            event.get("channel"),
            event.get("ts"),
            THANK_HIMOW_REACTION
        )
        '''say(
            text=f"{random.choice(THANK_HIMOW_REPLY)}",
            thread_ts=thread
        )'''
        return

    # blob
    if any(re.search(r"\b"+ re.escape(word) + r"\b", clean_text) for word in BLOB_WORDS):
        add_random_reaction(
            event.get("channel"),
            event.get("ts"),
            BLOB_REACTION
        )
        '''
        say(
            text=f"{random.choice(BLOB_REPLY)}",
            thread_ts=thread
        )'''
        return

    if clean_text in MEOW_COUNT:
        rankings = sorted(
            meow_count.items(),
            key=lambda x : x [1],
            reverse= True
        )

        message = "MEOWWW :cat-heart: MEOW RANKING :cat-heart: \n"
        say(text=message, thread_ts=thread)

        if not rankings :
            message += "MEOWWW::: NOOO meowwww :heartbreak: "

        else: 
            for i , (uid , count) in enumerate(rankings):
                message += f"{i+1}. <@{uid}> - {count} meowww :cat-heart:\n"

        say(text = message , thread_ts = thread)
        return

    if clean_text in HIMOW_COUNT:
        rankings = sorted(
            himow_count.items(),
            key=lambda x : x [1],
            reverse= True
        )

        message = "MEOWWW :cat-heart: HIMOW RANKING :cat-heart: \n"
        say(text=message, thread_ts=thread)

        if not rankings : 
            message += "MEOWWW ::: NOOO himowww :heartbreak: "

        else:
            for i , (uid ,count) in enumerate(rankings):
                message += f"{i+1}. <@{uid}> - {count} himowww :cat-heart:\n"

        say(text = message , thread_ts = thread)
        return



    # yes and no
    if any(word in x for word in YES_WORDS):
        try:
            app.client.reactions_add(
                channel=event.get("channel"),
                timestamp=event.get("ts"),
                name="yesyes"
            )
        except SlackApiError as error:
            print("YES ERROR:", error.response["error"])

    if any(word in x for word in NO_WORDS):
        try:
            app.client.reactions_add(
                channel=event.get("channel"),
                timestamp=event.get("ts"),
                name="no-no"
            )
        except SlackApiError as error:
            print("NO ERROR:", error.response["error"])


# Welcome new members
@app.event("member_joined_channel")
def welcome_new_member(event, say):

    user = event.get("user")
    channel = event.get("channel")

    if not user or not channel:
        return

    say(
        text=(f":yayayayayay::yayayayayay::yayayayayay: :cat-heart: welcome to <#{channel}> <@{user}> :cat-heart: if you have any doubts or need help, feel free to ask  Let's make this community awesome! :cat-heart::yayayayayay: :yayAYAYAYAY: :yayAYAYAYAY:"
        ),
        channel=channel
    )

# exiting members
@app.event("member_left_channel")
def exiting_members(event, say):

    user = event.get("user")
    channel = event.get("channel")

    if not user or not channel:
        return

    say(
        text=(f"MEOWWWWWWWW :sad-cat-thumbs-up: SOMEONE LEFT THE HIMOW :sadge: we will miss you tooo much!!!!!!! <@{user}>  :cat-heart:"
        ),
        channel=channel
    )

def send_personal_new_year(channel):
    try:
        members = app.client.conversations_members(
            channel=channel
        )
        for user_id in members["members"]:
            if user_id == BOT_ID:
                continue
            try:
                dm = app.client.conversations_open(
                    users=user_id
                )
                app.client.chat_postMessage(
                    channel=dm["channel"]["id"],
                    text=(
                        f":cat-heart: :partyblob::yay-cat: *HAPPY NEW YEAR 2027!!!* :partyblob::yay-cat: :cat-heart:\n\n"
                        f":cat-heart: HAPPY HAPPY NEW YEAR AND NEW BEGINNING :cat-heart:\n\n"
                        f"I HOPE YOUR 2027 IS FILLED WITH JOY, SUCCESS AND MEOWWW :cat-heart:\n\n"
                        f"MAKE SO MANY PROJECTS AND HAVE FUN WITH MEOWWW :cat-heart:\n\n"
                        f"— HIMOW CAT :himow:"
                    )
                )

                print("NEW YEAR DM SENT TO:", user_id)

            except SlackApiError as error:
                print("NEW YEAR DM ERROR:", error.response["error"])

    except SlackApiError as error:
        print("MEMBER FETCH ERROR:", error.response["error"])


# NEW YEAR CHANNEL MESSAGE
def send_year_message(wait, zones):
    time.sleep(max(0, wait))
    channel = MAIN_CHANNEL_ID[0]
    zone_text = ", ".join(zones)

    try:
        messages = app.client.chat_postMessage(
            channel=channel,
            text=(
                f"<!channel>\n\n"
                f":cat-heart: :partyblob::yay-cat: *HAPPY NEW YEAR 2027!!!* :partyblob::yay-cat: :cat-heart:\n\n"
                f":cat-heart: HAPPY HAPPY NEW YEAR AND NEW BEGINNING :cat-heart:\n\n"
                f"I HOPE YOUR 2027 IS FILLED WITH JOY, SUCCESS AND MEOWWW :cat-heart:\n\n"
                f"MAKE SO MANY PROJECTS AND HAVE FUN WITH MEOWWW :cat-heart:\n\n"
                f"— HIMOW CAT :himow:"
            )
        )

        app.client.files_upload_v2(
            channel=channel,
            file=os.path.join(
                os.path.dirname(__file__),
                "assest",
                "himow_new_year.webp"
            ),
            filename="himow_new_year.webp",
            title="Himow Happy New Year 2027"
        )

        app.client.pins_add(
            channel=channel,
            timestamp=messages["ts"]
        )

        print("NEW YEAR ANNOUNCEMENT SENT:", zone_text)

    except SlackApiError as error:
        print("NEW YEAR ERROR:", error.response["error"])
    except FileNotFoundError:
        print("NEW YEAR IMAGE NOT FOUND. CHECK YOUR ASSETS FOLDER.")


# NEW YEAR SCHEDULER
# NEW YEAR SCHEDULER
def new_year_message():

    min = 60
    sec = 60
    limit = 5

    for i in range(limit):
        print(f"HAPPY NEW YEAR BY :himow: 2027 {i+1}/{limit}")

        send_year_message(0, ["IST"])

        if i < limit - 1:
            time.sleep(5 * min * sec)
    print("NEW YEAR CELEBRATION REACHED THE END")



'''
    now = datetime.now(timezone.utc)
    announcements = {}

    for name, zone in ZONE.items():
        new_year = datetime(
            2027, 1, 1, 0, 0,
            tzinfo=ZoneInfo(zone)
        )
        
        new_time = new_year.astimezone(timezone.utc)

        if new_time > now:
            timestamp = new_time.timestamp()
            if timestamp not in announcements:
                announcements[timestamp] = []
            announcements[timestamp].append(name)

    for timestamp, zones in announcements.items():
        wait = timestamp - now.timestamp()
        threading.Thread(
            target=send_year_message,
            args=(wait, zones)
        ).start()


    ist_time = datetime(
        2027, 1, 1, 0, 0,
        tzinfo=ZoneInfo("Asia/Kolkata")
    )
    
    ist_utc = ist_time.astimezone(timezone.utc)
    wait = (ist_utc - now).total_seconds()

    if wait > 0:
        threading.Thread(
            target=lambda: (
                time.sleep(wait),
                send_personal_new_year(MAIN_CHANNEL_ID[0])
            )
        ).start()
        
    '''

if __name__ == "__main__":
    print("meowWw krish")
    threading.Thread(target=new_year_message).start()
    SocketModeHandler(app , os.environ.get("SLACK_APP_TOKEN")).start()
