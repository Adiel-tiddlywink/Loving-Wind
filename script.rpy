# The script of the game goes in this file.

# Declare characters used by this game. The color argument colorizes the
# name of the character.

define v = Character("Venti", color="#20e9df")
define a = Character("Aether", color="20d9df")
define ei = Character("Ei", color="abcdef")
image bg mondstadt = "mondstadtbackground.jpeg"
image venti = "venti.png"
image aether = "Aether.png"
image bg inazuma = "inazuma"
image ei = "ei.png"
# The game starts here.

label start:


    scene bg mondstadt:
        zoom 3.8
with fade
    # This shows a character sprite. A placeholder is used, but you can
    # replace it by adding a file named "eileen happy.png" to the images
    # directory.
label scene_a:
    show aether at left
    show venti at center:
        zoom 4.0
    a "Hi Venti!"
    v "Hi Traveller~!"
    a "Need something?"
    v "Some wine~."
menu: 
    "Get him wine.":
        "You got him the wine, he cracks you."
      
            
    "Don't get him wine.":
        "You don't get cracked."

label continue_story:

scene bg inazuma:
    zoom 7.0
with fade    
show ei at center:
    zoom 2.0
    ypos 1.0
ei "wassup fools im the electro annoyance"

return