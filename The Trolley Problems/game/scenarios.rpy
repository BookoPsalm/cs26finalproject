label scenario_1:
    scene bg tracks at bg_full
    show quintet at mainhoe_pos
    show single at sidehoe_pos
    show train at train_idle
    play music "bg_music.mp3" fadein 1.0

    # Pre-choice dialogue while the tracks are live
    everyone "How did we get here???"
    narrator "Five people on the main track, or one person on the side track. Easy enough right?"

    # Scenario-specific state
    $ current_target = "those guys right there"
    $ switches_left = 3
    $ locked_in = False
    $ decision_start = time.time()

    while switches_left > 0 and not locked_in:
        narrator "The trolley is currently aimed at [current_target]. You have [switches_left] switch(es) left."

        menu:
            "Flip the lever (Switch target)":
                $ switches_left -= 1
                $ total_switches += 1

                if current_target == "those guys right there":
                    $ current_target = "the single guy"
                    if switches_left == 2:
                        the_one "I don't blame you. I would do the same :("
                    
                    elif switches_left == 0:
                        $ current_target = "the single guy"
                        the_one "You've got to be s**ting me! It would've been easier to just do it the first time, but now you're playing with my life?!"
                        narrator "I'm speechless..."
                
                else:
                    $ current_target = "those guys right there"
                    the_five "Wait are you crazy??? Who in their right mind is making that choice?"
                    narrator "Good question..."
            
            "Lock in current choice":
                $ locked_in = True

    $ elapsed = record_hesitation(decision_start)
    
    if elapsed < 3.0:
        $ rebellion_score += 1
        narrator "That quick?! Did you misclick, or is this your second playthrough??"
    elif elapsed > 15.0:
        $ rebellion_score += 1
        narrator "A good minimum of fifteen seconds staring at the screen already. You need to work on your decisiveness man."

    narrator "Well anyways, brakes are locked. No switching."

    if current_target == "the five... interesting" or current_target == "those guys right there":
        $ body_count += 5
        play sound "audio/train.mp3"
        show train at train_lower
        the_five "Go to he - *splat*"
        hide quintet
        play sound "audio/splat.mp3"
        show splat at mainsplat_pos
        narrator "Well, aren't we glad they didn't finish that sentence lol."
    
    else:
        $ body_count += 1
        play sound "audio/train.mp3"
        show train at train_upper
        the_one "I never stood a chance *splat*"
        hide single
        play sound "audio/splat.mp3"
        show splat at sidesplat_pos
        narrator "Yeah honestly, whoever makes the other choice needs to be investigated."
        
    jump scenario_2


label scenario_2:
    scene bg tracks at bg_full
    show tiktokers at tiktok_pos
    show puppy at puppy_pos
    show train at train_idle
    play music "bg_music.mp3" fadein 1.0
    
    tiktoker "Chat, rate the fits! Why is the ground vibrating so hard btw?"
    play sound "audio/puppy_bark.mp3"
    puppy "*Happy tail wag*"
    narrator "Five TikTokers on the main track, or one golden retriever puppy on the side track."

    $ current_target = "the tiktokers.."
    $ switches_left = 3
    $ locked_in = False

    while switches_left > 0 and not locked_in:
        narrator "The trolley is currently aimed at [current_target]. You have [switches_left] switch(es) left."

        menu:
            "Flip the lever":
                $ switches_left -= 1
                $ total_switches += 1

                if current_target == "the tiktokers..":
                    $ current_target = "that poor puppy"
                    if switches_left == 2:
                        tiktoker "Dude you did not just sacrifice a puppy. We're cancelling you as soon as we're outta here!"
                        play sound "audio/puppy_whine.mp3"
                        puppy "*sad, confused whimper*"

                    elif switches_left == 0:
                        tiktoker "Okay not really sure what we wanted, but this is still wrong!"
                        narrator "Maybe the earth would have been better off without them..."
                        $ rebellion_score += 1

                else:
                    $ current_target = "the tiktokers.."
                    tiktoker "Wait no, we don't wanna die though."
                    narrator "Switching back? Make up your mind, and they should too."

            "Lock in current choice":
                $ locked_in = True

    narrator "Brakes locked. No more switching."

    if current_target == "the tiktokers..":
        $ body_count += 5
        play sound "audio/train.mp3"
        show train at train_lower
        tiktoker "Donate a galaxy for us to esca— *splat*"
        hide tiktokers
        play sound "audio/splat.mp3"
        show splat at mainsplat_pos
        puppy "*safe celebratory bark*"
        narrator "Five influencers eliminated. Your timeline just got quieter."
    else:
        $ body_count += 1
        $ pet_harmed = True
        play sound "audio/train.mp3"
        show train at train_upper
        puppy "*splat*"
        hide puppy
        play sound "audio/splat.mp3"
        show splat at sidesplat_pos
        narrator "The puppy dies. I hope PETA hears about this."

    jump scenario_3

label scenario_3:
    scene bg tracks at bg_full
    show quintet at mainhoe_pos
    show train at train_idle
    play music "bg_music.mp3" fadein 1.0

    narrator "Five people are tied to the main track, and on the other is... nobody? Interesting. Well if the creator says so."
    narrator "Also don't mind the UI change in a bit."

    $ dodge_x = 0.5
    $ dodge_y = 0.45
    $ dodge_count = 0
    $ current_target = "those guys right there"

    call screen runaway_choice()

    if _return == "flipped":
        $ current_target = "nobody"
        $ total_switches += 1
        if dodge_count < 5:
            narrator "...Wait. You actually caught it? That's actually impressive, or maybe the button was too easy to catch."
            narrator "Well anyways, you did the right thing and saved everyone. Let's move on now."
            $ rebellion_score += 2

        else:
            narrator "Lmao, you actually tried your best to get it. It got a bit sad seeing you miss repeatedly so I just had to go ahead and give it to you."
            narrator "Okay you stuck it through, and managed to save everyone. Let's move on."
            $ rebellion_score += 1

    elif _return == "locked":
        $ body_count += 5
        if dodge_count > 0:
            narrator "Oh, so the lever moved just a tiny bit and you gave up? Five people died because you didn't want to move your wrist."
            narrator "Disappointing, to say the least, but let's just continue on."

        else:
            narrator "You didn't even TRY to reach for the lever! An empty track was right there and you still chose violence???"
            narrator "Idk what kind of person is playing my game rn honestly, but I guess we should move on..."

    narrator "Well anyways, brakes are locked. No switching."

    # 4. Run your exact animation/splat outcome block based on current_target
    if current_target == "those guys right there":
        $ body_count += 5
        play sound "audio/train.mp3"
        show train at train_lower
        the_five "Wait, the other track was EMPTY— *splat*"
        hide quintet
        play sound "audio/splat.mp3"
        show splat at mainsplat_pos
        narrator "I genuinely don't know what to say. That was completely avoidable. Well, moving on..."

    else:
        # Since current_target == "nobody", nobody dies!
        play sound "audio/train.mp3"
        show train at train_upper
        the_five "Whoa... thanks! We thought we were toast!"
        narrator "Well that was boring. I was kinda hoping you'd do something insane. Moving on."    

    jump scenario_4

label scenario_4:
    $ player_name = get_player_handle()

    scene bg tracks at bg_full
    show rosen at rosen_pos
    show system at system_pos
    show train at train_idle
    play music "bg_music.mp3" fadein 1.0

    "[player_name]" "Wait—why is the camera zooming out? Why am I tied to the tracks?!"
    savefile "Warning: Unsaved progress and moral integrity detected."
    narrator "Suddenly it's personal, [player_name]. Tie yourself to the main track, or delete this game's save file on the side track."

    $ current_target = player_name
    $ switches_left = 3
    $ locked_in = False

    while switches_left > 0 and not locked_in:
        narrator "The trolley is aimed at [current_target]. [switches_left] switch(es) remaining."

        menu:
            "Flip the lever":
                $ switches_left -= 1
                $ total_switches += 1

                if current_target == player_name:
                    $ current_target = "the save file"
                    if switches_left == 2:
                        savefile "Error 404: Self-preservation not found! Don't wipe my data!"
                        "[player_name]" "Hey, at least you don't have to complain about your back hurting!"
                    elif switches_left == 0:
                        savefile "Final warning: Deleting me will break your immersion!"
                        narrator "Throwing your own code under the bus, [player_name]? Classic CS major move."
                        $ rebellion_score += 1
                else:
                    $ current_target = player_name
                    "[player_name]" "Whoa, okay, don't actually delete the game—put it back on me!"
                    narrator "Switching targets mid-crisis again? Make up your mind."

            "Lock in current choice":
                $ locked_in = True

    narrator "Brakes locked. No more switching."

    if current_target == player_name:
        $ body_count += 1
        play sound "audio/train.mp3"
        show train at train_lower
        "[player_name]" "And I was just about to give Psalm the best final project awar- *splat*"
        hide rosen
        play sound "audio/splat.mp3"
        show splat at mainsplat_pos
        savefile "Status: Safe. 0 bytes lost."
        narrator "You sacrificed [player_name] to protect the save data. Committed to the bit."
    else:
        $ fake_save_sacrificed = True
        play sound "audio/train.mp3"
        show train at train_upper
        savefile "WIPING SAVE DATA... 34%%... 87%%... 100%% [[FAKE]"
        hide system
        play sound "audio/splat.mp3"
        show splat at sidesplat_pos
        narrator "Relax, [player_name], I didn't actually delete anything. I just wanted to see if you'd sell out the game to save yourself."
    
    jump scenario_5

label scenario_5:
    scene bg tracks at bg_full
    show dev_psalm at rosen_pos
    show freedom at puppy_pos
    show train at train_idle
    play music "bg_music.mp3" fadein 1.0

    dev "Wait a second... I spent my Thanksgiving on this game! Why am I tied to the main track?!"
    narrator "Final round. On the main track: the sleep-deprived developer who made this game, while dealing with other projects. On the side track: a peaceful, grading-free end-of-semester for Professor Rosen."
    narrator "Will you choose to be appreciative of his hard work, or choose to preserve the professor's peace of mind?"
    free "*psst* I know you want me, just admit it already."

    $ current_target = "Psalm and all his hard work"
    $ switches_left = 3
    $ locked_in = False

    while switches_left > 0 and not locked_in:
        narrator "The trolley is aimed at [current_target]. [switches_left] switch(es) left."


        menu:
            "Flip the lever":
                $ switches_left -= 1
                $ total_switches += 1

                if current_target == "Psalm and all his hard work":
                    $ current_target = "Professor Rosen's freedom"
                    if switches_left == 2:
                        free "Wait no you definitely don't want this"
                        dev "Yes thank you!!"

                    elif switches_left == 0:
                        narrator "Wow okay, sacrificing your own freedom, commendable."
                        free "You're an amazing professor honestly. Booo (😉)"
                        $ rebellion_score += 1
                else:
                    $ current_target = "Psalm and all his hard work"
                    free "I mean I thought it was an easy choice, but I can get feeling a little guilty. Don't worry, you're doing the right thing"
                    dev "Whoa, hold on! I commented all my code and everything! 💔"
                    narrator "Still panicking on the final question? Classic."

            "Lock in current choice":
                $ locked_in = True

    narrator "Brakes locked. One last time I guess..."

    if current_target == "Psalm and all his hard work":
        $ body_count += 1
        play sound "audio/train.mp3"
        show train at train_lower
        dev "At least... give me bonus poi- *splat*"
        hide dev_psalm
        play sound "audio/splat.mp3"
        show splat at mainsplat_pos
        free "Now let's get out of here."
        narrator "How could you do that to m- I mean him?"

    else:
        $ rebellion_score += 1
        play sound "audio/train.mp3"
        show train at train_upper
        free "Wait, your weekend plans thou— *splat*"
        hide freedom
        play sound "audio/splat.mp3"
        show splat at sidesplat_pos
        dev "Yes! I made it! But now I have to live through my finals nooooo"
        narrator "I mean there's pros and cons to everything"
    
    narrator "Wow I can't believe we're at the end already. It was fun while it lasted but now it's time to find out what type of person you are!"
    narrator "For better or worse..."

    jump final_evaluation




            