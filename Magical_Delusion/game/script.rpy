# The script of the game goes in this file.

# Declare characters used by this game. The color argument colorizes the
# name of the character.


define y = Character("Yuki")


# The game starts here.

label start:

    # Show a background. This uses a placeholder by default, but you can
    # add a file (named either "bg room.png" or "bg room.jpg") to the
    # images directory to show it.

    scene bg room

    # This shows a character sprite. A placeholder is used, but you can
    # replace it by adding a file named "yuki happy.png" to the images
    # directory.

    show yuki happy

    # These display lines of dialogue.

    y "I am so happy to see you all"
    hide yuki happy
    show yuki sad
    y "But why didn't you guys tell me you would come back to me? Waaahh..."

    menu: 
        "Hug them":
            jump hug
        "Run away crying":
            jump runaway


    #OUTSIDE OF THE LABEL START

    label hug: 
        #write your code here
        show yuki openarms
        y "COME HERE GUYS WAHHHH"
        y "I NEED A HUG"
        return 

    label runaway:
        #write your code here 
        show yuki scared
        y "You guys-"
        y "You aren't real!"
        y "My friends wouldn't do that!"
        hide yuki scared
        show yuki running
        y "Catch me if you can losers!"
        "Yuki ran away."
        return
