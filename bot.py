import os
import random
import re 
import time 
from dotenv import load_dotenv
from slack_bolt import App
from slack_bolt.adapter.socket_mode import SocketModeHandler
from datetime import datetime, timedelta , timezone
from zoneinfo import ZoneInfo
from slack_sdk.errors import SlackApiError

load_dotenv()

app = App(token=os.environ.get("SLACK_BOT_TOKEN"))

ID = ["U0A8AA05GMC","U0AS3UCTVKK","U0ANSBEJBC7","U0C5YJG8XM4"]
HELP_ID = "F0CRG6AF00Z"
MAIN_CHANNEL_ID = "C0CS8FW2UJC"
BULLETIN_ID = "C0CKT7C6NTW"
BOT_ID = "D0CRSRP125R"
GREETING_WORDS = ["hi", "hii","elloo","elloooo","ellooo","hi <@{BOT_ID}>","hello","hello <@{BOT_ID}> ","hey","heyy","heyyy","heyyyy","heyyyyy","heyyyyyy","heyyyyyyy","heyyyyyyyy","heyyyyyyyyy"]
MEOW_WORDS = ["meow :cat-heart: ", "meow", "meowww", ":cat-heart: meowwww", "meow :cat-heart: meow", ":cat-heart: meow meoww", "meow meowww :cat-heart:","meoww","meowwwww","meoww <@{BOT_ID}>","meowww <@{BOT_ID}>","meowwwww <@{BOT_ID}>"]
GM_WORDS = ["good morning","gmm","gmmm","gm","good morning <@{BOT_ID}>"]
GN_WORDS = ["gn","gnnn","gnn","good night","good night <@{BOT_ID}>"]
HELP_WORDS = ["help", "help me", "need help", "anyone help", "support","how many "]
BAD_WORDS = ["wtf","fu_k","fuck","f_ck","f_u_c_k","fucking","bitch","asshole","wf"]
OK_WORDS = ["OK","OKKK","OKO","ok","okk","oko","ookk","okay","okkk","okkkk","okkkkk","okkkkkk","okkkkkkk","okkkkkkkk","Okieeee","okieee","okiee","okie","okiee <@{BOT_ID}>","okie <@{BOT_ID}>"]
THANKS_WORDS = ["thanks","thank you","thankyou","thank u","thank u so much","thank you so much","thanks a lot","thanks alot", "tk","ty" ]
GOODBYE_WORDS = ["bye","goodbye","see you","see ya","see u","see you later","see ya later","see u later","bye bye",]
THANKS_REACTION= ["cat-heart","hedgehog-love","smirky","heart", "cat-music","blob_bounce", "cat-sip","cat_blob", "cat-wave","cat-woah"]
GOODBYE_REACTION = [ "cat-heart", "hedgehog-love", "cat-wave" ,"cat_blob","byee","anya-sad","agahi","lulu-jumping-on-the-bed","an2","uuh"]
YES_WORDS = ["yes","yess","yep","yea","yeah","yup","ye","ya","yah"]
NO_WORDS = ["no","nope","nah","nay","nuh","noo","nooo","noooo"]
THREAD_REPLY_COUNT = {}

def reply_limit(user, thread):
    key= (user, thread)

    count = THREAD_REPLY_COUNT.get(key, 0)
    if count >= 5:
        return False
    THREAD_REPLY_COUNT[key] = count + 1
    return True


#mention 
@app.event("message")
def on_message(event, say):

    if event.get("bot_id") or event.get("subtype"):
        return

    text = event.get("text", "")
    lcase = text.lower().strip()
    clean_text = re.sub(r"[^\w\s]"," ", lcase).strip()
    x = clean_text.split()

    user = event.get("user")
    thread = event.get("thread_ts") or event.get("ts")

    ##if not reply_limit(user, thread):
    ##    return


    # Bad words
    if any(word in clean_text.split() for word in BAD_WORDS):
        say(
            text=f"MEOWWW! Hey <@{user}>, don't use bad words in this channel! Be nice or the cat will be angry! :cat-gun:",
            thread_ts=thread
        )
        return

    # yes and no 
    x = clean_text.split()
    if any(word in x for word in YES_WORDS):
        print("YES", clean_text)
        try:
            response = app.client.reactions_add(
                channel=event.get("channel"),
                timestamp=event.get("ts"),
                name="yesyes"
            )
            print("YES REACTION:", response)

        except SlackApiError as error:
            print("YES ERROR:", error.response.data)

    if any(word in x for word in NO_WORDS):
        print("NO", clean_text)
    
        try:
            response = app.client.reactions_add(
                channel=event.get("channel"),
                timestamp=event.get("ts"),
            name="no-no"
            )
            print("NO REACTION:", response)

        except SlackApiError as error:
            print("NO ERROR:", error.response.data)

    if any(word in x for word in YES_WORDS + NO_WORDS):
        return
        
    # Mention
    if any(f"<@{uid}>" in text for uid in ID):
        say(
            text=f" <@{user}> Please allow me a moment to prepare a response.... I will get back to you shortly! :cat-heart: ",
            thread_ts=thread
        ) 

        app.client.reactions_add(
                    channel=event.get("channel"),
                    timestamp=event.get("ts"),
                    name="cat_typing"
                )
        return

    # Greeting
    if clean_text in GREETING_WORDS:
        say(
            text=f"MEOWWW :cat-heart: Hello <@{user}>! Welcome to meghaclub! ",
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
            text=f"MEOWWW :cat-heart: <@{user}> Need help then ask in <#{HELP_ID}>  if not need any help then you can cat meowww :cat-heart: ",
            thread_ts=thread
        )
        return

        
    # Meow
    if clean_text in MEOW_WORDS:

        if not reply_limit(user, thread):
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
        try:
            app.client.reactions_add(
                channel=event.get("channel"),
                timestamp=event.get("ts"),
                name=random.choice(THANKS_REACTION)
            )
        except SlackApiError as error:
            print("THANKS ERROR:", error.response.data)
        return 

    #goodbye 
    if any(re.search(r"\b" + re.escape(word) + r"\b", clean_text) for word in GOODBYE_WORDS):
        app.client.reactions_add(
            channel=event.get("channel"),
            timestamp=event.get("ts"),
            name=random.choice(GOODBYE_REACTION)
        )
        return


# Welcome new members
@app.event("member_joined_channel")
def welcome_new_member(event, say):

    user = event.get("user")
    channel = event.get("channel")

    if not user or not channel:
        return

    say(
        text=(f":yayayayayay::yayayayayay::yayayayayay: :cat-heart: welcome to CHANNEL <@{user}> :cat-heart: if you have any doubts or need help, feel free to ask  Let's make this community awesome! :cat-heart::yayayayayay: :yayAYAYAYAY: :yayAYAYAYAY:"
        ),
        channel=channel
    )




if __name__ == "__main__":
    print("meowWw krish")
    SocketModeHandler(app , os.environ.get("SLACK_APP_TOKEN")).start()
    