# Characters
define narrator = Character("Narrator", color="#e0e0e0")
define everyone = Character("Everyone", color = "#858382")
define the_one = Character("Single", color = "#ff6b6b")
define the_five = Character("Five Guys (non-restaurant)", color = "#ed097b")
define tiktoker = Character("The Process House (tiktokers)", color="#4609ed")
define puppy = Character("Cute Puppy", color="#ffd166")
define savefile = Character("System", color="#4a4a4a")
define dev = Character("Psalm (The Dev)", color="#4fc3f7")
define free = Character("Freedom", color="#ffb74d")

# Default variables
default body_count = 0
default hesitation_times = []
default avg_hesitation_time = 0.0
default pet_harmed = False
default total_switches = 0
default rebellion_score = 0
default fake_save_sacrificed = False
default persistent.unlocked_titles = []

init python:
    import time
    import random
    import os
    import getpass

    dodge_x = 0.5
    dodge_y = 0.45
    dodge_count = 0
    
    def record_hesitation(start_ts):
        elapsed = round(time.time() - start_ts, 2)
        hesitation_times.append(elapsed)
        return elapsed

    def finalize_hesitation_avg():
        global avg_hesitation_time
        if len(hesitation_times) > 0:
            avg_hesitation_time = round(sum(hesitation_times) / len(hesitation_times), 2)
        else:
            avg_hesitation_time = 0.0
    
    def move_runaway_button():
        global dodge_x, dodge_y, dodge_count
        if dodge_count < 5:
            dodge_count += 1
            dodge_x = round(random.uniform(0.2, 0.8), 2)
            dodge_y = round(random.uniform(0.15,0.50), 2)
            renpy.restart_interaction()

    def get_player_handle():
        # 1. Check standard environment variables first (works reliably in GUI apps)
        for env_key in ("USER", "USERNAME", "LOGNAME"):
            name = os.environ.get(env_key)
            if name and name.lower() not in ("root", "admin", "administrator"):
                return name

        # 2. Extract the folder name from the user's home directory (e.g., /Users/psalm -> psalm)
        try:
            home_name = os.path.basename(os.path.expanduser("~"))
            if home_name and home_name.lower() not in ("root", "var", "tmp", "~"):
                return home_name
        except Exception:
            pass

        # 3. Fallback to getpass / os.getlogin
        try:
            name = getpass.getuser()
            if name and name.lower() != "root":
                return name
        except Exception:
            pass

        return "CS_Student"
    
    ALL_TITLES = {
        "Final Boss of Trolley Problems": "You broke the pacing, flipped the switches endlessly, and racked up chaos across the board.",
        "Unforgivable Speedrun": "You racked up massive casualties and hurt the golden retriever. Even the narrator refuses to defend your moral compass.",
        "Scorched Earth Policy": "You flattened people on the tracks and happily threw the save file under the train. Nothing is sacred.",
        "Indecisive Serial Switcher": "You couldn't make up your mind, flipped the lever constantly, and somehow still left a trail of disaster behind you.",
        "Public Enemy #1 (and #2)": "You broke the rules, defied the premise, and still maximized the body count along the way.",
        "Decisive Menace": "No hesitation, no second thoughts, just straight carnage. You treated the trolley like a bowling ball.",
        "Why Did You Even Switch?!": "You flipped the lever back and forth like a DJ and still ended up hurting the puppy.",
        "Fourth-Wall Saboteur": "You pushed every boundary in the script and sacrificed the save file without blinking. The narrator is keeping an eye on you.",
        "Anxious Perfectionist": "You stressed over every single switch, overthought the whole thing, and still came out with minimal blood on your hands.",
        "Calculated Troublemaker": "You bent or broke the rules without turning the tracks into a warzone.",
        "Suspiciously Wholesome": "Somehow you kept casualties low and spared the dog. Either you have a heart of gold or you're overcompensating.",
        "Model Citizen (Allegedly)": "Low casualties, spared the save file, played mostly by the rules—almost suspiciously normal for a trolley game.",
        "Zero Doubt, Pure Chaos": "You didn't waffle for a second. Whatever happened, you owned it immediately.",
        "Certified NPC": "Calm, predictable, and completely unbothered. Even the narrator isn't sure how to roast you.",
        "Unclassifiable Wildcard": "Your stats refused to fit into a single box. Even the algorithm gave up trying to psychoanalyze you.",
    }

    def unlock_title(title_name):
        if persistent.unlocked_titles is None:
            persistent.unlocked_titles = []
        if title_name not in persistent.unlocked_titles:
            persistent.unlocked_titles.append(title_name)



screen runaway_choice():
    textbutton "Flip the lever (Save everyone!)":
        align (dodge_x, dodge_y)
        text_size 25
        background "#2b2b2b"
        hover_background "#4a4a4a"
        padding (25, 15)
        hovered Function(move_runaway_button)
        action Return("flipped")
    
    textbutton "Lock in current choice (Run over 5 people ig)":
        align (0.5, 0.6)
        text_size 25
        background "#2b2b2b"
        hover_background "#7a1c1c"
        padding (25, 15)
        action Return("locked")

screen achievements_screen():
    tag menu
    modal True

    add "#181a20"

    vbox:
        xalign 0.5
        yalign 0.5
        spacing 20
        xmaximum 900

        hbox:
            xfill True
            text "TITLES & ACHIEVEMENTS" size 38 bold True color "#ffffff"
            text "[len(persistent.unlocked_titles)] / [len(ALL_TITLES)] Unlocked" size 26 yalign 0.5 xalign 1.0 color "#ffd54f"

        viewport:
            ysize 520
            scrollbars "vertical"
            mousewheel True

            vbox:
                spacing 12
                xfill True

                for title_name, desc_text in ALL_TITLES.items():
                    $ is_unlocked = (persistent.unlocked_titles is not None) and (title_name in persistent.unlocked_titles)

                    frame:
                        xfill True
                        padding (18, 14)
                        background ("#252932" if is_unlocked else "#1d2027")

                        vbox:
                            spacing 4
                            if is_unlocked:
                                text "[title_name]" size 24 bold True color "#81c784"
                                text "[desc_text]" size 19 color "#e0e0e0"
                            else:
                                text "??? (Locked)" size 24 bold True color "#757575"
                                text "Complete a run under different conditions to discover this title." size 18 italic True color "#5c5c5c"

        hbox:
            spacing 24
            xalign 0.5

            textbutton "Back":
                action Return()
                text_size 24

            textbutton "Reset Titles":
                action SetField(persistent, "unlocked_titles", [])
                text_size 24


label start:
    # Reset stats on a fresh playthrough
    $ body_count = 0
    $ total_switches = 0
    $ rebellion_score = 0

    scene bg tracks at bg_full
    play music "bg_music.mp3" fadein 1.0
    narrator "Welcome to the Moral & Ethical Evaluation Test. Totally serious science."
    narrator "I can't wait to see what kind of player I'm dealing with today."

    jump scenario_1
