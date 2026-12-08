label final_evaluation:
    scene bg tracks at bg_full
    narrator "Simulation complete. Compiling your official psychological and ethical profile..."

    python:
        HIGH_BODY = 14
        LOW_BODY = 5
        HIGH_SWITCHES = 7
        LOW_SWITCHES = 3
        HIGH_REB = 4

        high_body = body_count >= HIGH_BODY
        low_body = body_count <= LOW_BODY
        high_switches = total_switches >= HIGH_SWITCHES
        low_switches = total_switches <= LOW_SWITCHES
        high_reb = rebellion_score >= HIGH_REB

        # Ordered from most specific/multi-condition to broader pairings
        if high_body and high_switches and high_reb:
            eval_title = "Final Boss of Trolley Problems"
            eval_desc = "You broke the pacing, flipped the switches endlessly, and racked up chaos across the board."

        elif high_body and pet_harmed:
            eval_title = "Unforgivable Speedrun"
            eval_desc = "You racked up massive casualties and hurt the golden retriever. Even the narrator refuses to defend your moral compass."

        elif high_body and fake_save_sacrificed:
            eval_title = "Scorched Earth Policy"
            eval_desc = "You flattened people on the tracks and happily threw the save file under the train. Nothing is sacred."

        elif high_body and high_switches:
            eval_title = "Indecisive Serial Switcher"
            eval_desc = "You couldn't make up your mind, flipped the lever constantly, and somehow still left a trail of disaster behind you."

        elif high_body and high_reb:
            eval_title = "Public Enemy #1 (and #2)"
            eval_desc = "You broke the rules, defied the premise, and still maximized the body count along the way."

        elif high_body and low_switches:
            eval_title = "Decisive Menace"
            eval_desc = "No hesitation, no second thoughts, just straight carnage. You treated the trolley like a bowling ball."

        elif pet_harmed and high_switches:
            eval_title = "Why Did You Even Switch?!"
            eval_desc = "You flipped the lever back and forth like a DJ and still ended up hurting the puppy."

        elif high_reb and fake_save_sacrificed:
            eval_title = "Fourth-Wall Saboteur"
            eval_desc = "You pushed every boundary in the script and sacrificed the save file without blinking. The narrator is keeping an eye on you."

        elif low_body and high_switches:
            eval_title = "Anxious Perfectionist"
            eval_desc = "You stressed over every single switch, overthought the whole thing, and still came out with minimal blood on your hands."

        elif low_body and high_reb:
            eval_title = "Calculated Troublemaker"
            eval_desc = "You bent or broke the rules without turning the tracks into a warzone."

        elif low_body and not pet_harmed:
            eval_title = "Suspiciously Wholesome"
            eval_desc = "Somehow you kept casualties low and spared the dog. Either you have a heart of gold or you're overcompensating."

        elif low_body and not fake_save_sacrificed:
            eval_title = "Model Citizen (Allegedly)"
            eval_desc = "Low casualties, spared the save file, played mostly by the rules—almost suspiciously normal for a trolley game."

        elif low_switches and (high_reb or fake_save_sacrificed):
            eval_title = "Zero Doubt, Pure Chaos"
            eval_desc = "You didn't waffle for a second. Whatever happened, you owned it immediately."

        elif low_body and low_switches and not high_reb and not pet_harmed and not fake_save_sacrificed:
            eval_title = "Certified NPC"
            eval_desc = "Calm, predictable, and completely unbothered. Even the narrator isn't sure how to roast you."

        else:
            eval_title = "Unclassifiable Wildcard"
            eval_desc = "Your stats refused to fit into a single box. Even the algorithm gave up trying to psychoanalyze you."

    narrator "FINAL RESULT: [eval_title]"
    narrator "[eval_desc]"
    narrator "Stats — Casualties: [body_count] | Switches: [total_switches] | Rebellion: [rebellion_score]"
    narrator "Thanks for playing!"

    $ unlock_title(eval_title)

    menu:
        "View Unlocked Titles ([len(persistent.unlocked_titles)] / [len(ALL_TITLES)])":
            call screen achievements_screen

        "Play Again":
            jump start

        "Quit":
            return

    return