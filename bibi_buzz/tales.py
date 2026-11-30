"""The fairy tales (public-domain classics) as story scripts, told in short, simple sentences for ages 2-6."""
import math

from . import cloudtts as CT
from . import ktts as KT
from . import voice as VO
from .story import Tale, ease, HEAD

NAR = ("en-US-JennyNeural", "-6%", "+0Hz")
ANA = "en-US-AnaNeural"
GUY = "en-US-GuyNeural"
ARIA = "en-US-AriaNeural"

TAGS = ["fairy tale", "bedtime story", "kids story", "story for kids", "animated story", "story time", "cartoon for kids",
        "Bibi Buzz TV", "children stories", "toddler stories"]


def _intro(t, title_lines, line2, mood="title"):
    sc = t.scene("Welcome", "meadow_open", mood=mood, title="Intro", drift=0.0)
    sc.actor("bibi", "bibi", 250, 600, 1.15).actor("pip", "pip", 1030, 610, 1.05)
    sc.nar("Welcome to Bibi Buzz story time!", ("fx", "title", 0, 0, {"at": 0.0, "dur": 60.0, "lines": title_lines}), ("fx", "sparkle", 640, 420, {"at": 0.6, "dur": 3.0, "r": 330}))
    sc.nar(line2, ("fx", "sparkle", 640, 420, {"at": 0.2, "dur": 3.0, "r": 300}), tail=0.7)
    return sc


def _outro(t, moral, bye="The End. Thank you for watching!", bg="meadow_open", caption=None):
    sc = t.scene("The End", bg, mood="triumph", title="The End", drift=0.0)
    sc.actor("bibi", "bibi", 230, 600, 1.1).actor("pip", "pip", 520, 610, 1.0).actor("mo", "mo", 800, 612, 1.0).actor("lila", "lila", 1060, 604, 1.0)
    sc.nar(moral, ("fx", "caption", 0, 0, {"at": 0.4, "dur": 60.0, "text": caption or moral_caption(moral)}), ("fx", "sparkle", 640, 300, {"at": 0.3, "dur": 4.0, "r": 360}), tail=0.6)
    sc.nar(bye, ("fx", "the_end", 0, 0, {"at": 0.0, "dur": 60.0, "sub": "Bibi Buzz TV"}), ("fx", "confetti", 0, 0, {"at": 0.4, "dur": 60.0}), tail=1.2)
    _cta(t, bg)
    return sc


# YouTube switches the comments, end screens and the subscribe watermark off for videos made for kids, so every tale ends with its
# own "Like / Subscribe" card (buttons drawn by storyprops.cta; the pointer presses them while the narrator says the words).
CTA_LINE = "If you liked this story, please like and subscribe! See you at the next story. Bye bye!"
CTA_CAPTION = "Like and subscribe for more stories!"
# seconds after the scene's narration beat starts (the voice starts 0.25 s later): the pointer presses Like on the end of the word
# "like" / "beğen" and Subscribe on the end of "subscribe" / "abone ol" (measured on a test render with the real voices)
CTA_CLICKS = {"en": (1.95, 2.7), "tr": (2.05, 2.6)}


def _cta(t, bg):
    sc = t.scene("Like and subscribe", bg, mood="happy", drift=0.0)          # no title = no chapter of its own
    sc.actor("bibi", "bibi", 230, 600, 1.1).actor("pip", "pip", 520, 610, 1.0).actor("mo", "mo", 800, 612, 1.0).actor("lila", "lila", 1060, 604, 1.0)
    like, sub = CTA_CLICKS.get(t.lang, CTA_CLICKS["en"])
    sc.nar(CTA_LINE, ("fx", "confetti", 0, 0, {"at": sub, "dur": 60.0}),                      # (drawn first, so the buttons stay on top)
           ("fx", "cta", 640, 215, {"at": 0.0, "dur": 60.0, "like": like, "sub": sub}),
           ("fx", "caption", 0, 0, {"at": 0.3, "dur": 60.0, "text": CTA_CAPTION}),
           ("sfx", "pop", {"at": 0.05}), ("sfx", "pop", {"at": 0.3}), ("sfx", "ding", {"at": like + 0.05}), ("sfx", "pop", {"at": like}),
           ("sfx", "ding", {"at": sub + 0.05}), ("sfx", "pop", {"at": sub}), ("sfx", "sparkle", {"at": sub + 0.1}), tail=1.8)
    return sc


def moral_caption(moral):
    return moral if len(moral) <= 52 else moral.split(". ")[0].rstrip(".!") + "!"


# ================================================================================================ the three little pigs
PIG1 = dict(outfit="#E2574C", hat_kind="straw")
PIG2 = dict(outfit="#3E8EDE", hat_kind="cap", hat_color="#FFD21F")
PIG3 = dict(outfit="#3DB54A", hat_kind="helmet")
MAMA = dict(outfit="#FF8FB0", apron=True, hat_kind="bonnet", skin="#FFC1D2")
WOLF = dict(fur="#8E9AB0", scarf="#E2574C")


def three_little_pigs(lang="en"):
    t = Tale("tale-three-little-pigs", "The Three Little Pigs | Fairy Tale Story for Kids | Bibi Buzz TV",
             "Huff, puff, and a house that will not fall! Watch the classic fairy tale of The Three Little Pigs and the Big Bad Wolf: "
             "one pig builds with straw, one with sticks and one with strong bricks. A gentle, colorful animated story in simple English for toddlers and preschoolers.",
             TAGS + ["three little pigs", "the three little pigs", "big bad wolf", "huff and puff"],
             {"nar": NAR, "mama": (ARIA, "-4%", "+0Hz"), "pig1": (ANA, "-4%", "+18Hz"), "pig2": (ANA, "-4%", "+8Hz"),
              "pig3": (ANA, "-6%", "+0Hz"), "wolf": (GUY, "-10%", "-6Hz")}, lang=lang)
    t.bubble_tint = {"wolf": "#E8ECF6", "pig1": "#FFE3E0", "pig2": "#DDECFF", "pig3": "#DDF5DE", "mama": "#FFE9F2"}
    t.cover = dict(bg="meadow", title=("THE THREE", "LITTLE PIGS"), size=122, gap=122,
                   actors=[("p1", "pig", 170, 702, 1.45, 1, "surprised", PIG1), ("p2", "pig", 395, 708, 1.45, 1, "scared", PIG2),
                           ("p3", "pig", 620, 702, 1.45, 1, "cheer", PIG3), ("wolf", "wolf", 1040, 712, 1.4, -1, "blow", WOLF)])
    _intro(t, ("THE THREE", "LITTLE PIGS"), "Today's story is... The Three Little Pigs!")

    # ---------------------------------------------------------------- 1 mama pig
    s = t.scene("Mama Pig's house", "meadow", mood="happy", title="Mama Pig and her three little pigs")
    s.prop("home", "cottage", 330, 566, 0.95)
    s.actor("mama", "pig", 760, 612, 1.12, face=1, **MAMA)
    s.actor("pig1", "pig", 930, 628, 0.9, face=-1, **PIG1).actor("pig2", "pig", 1040, 636, 0.9, face=-1, **PIG2).actor("pig3", "pig", 1150, 628, 0.9, face=-1, **PIG3)
    s.nar("Once upon a time, a mama pig lived in a cozy little house, with her three little pigs.",
          ("pose", "pig1", "happy"), ("pose", "pig2", "happy"), ("pose", "pig3", "happy"))
    s.nar("The three little pigs grew bigger and bigger, until one day it was time to build houses of their own.",
          ("pose", "pig1", "idle"), ("pose", "pig2", "idle"), ("pose", "pig3", "idle"))
    s.say("mama", "My dear little pigs, it is time to build your own houses!", ("pose", "mama", "wave", {"at": "40%"}))
    s.say("mama", "Work hard, and stay safe. And watch out for the big bad wolf!",
          ("pose", "pig1", "scared", {"at": "75%"}), ("pose", "pig2", "scared", {"at": "75%"}), ("pose", "pig3", "scared", {"at": "75%"}))
    s.say("pig1", "Do not worry, Mama! I will build my house very fast!",
          ("pose", "pig1", "cheer"), ("pose", "pig2", "idle"), ("pose", "pig3", "idle"), ("pose", "mama", "idle"))
    s.nar("So the little pigs hugged their mama, and off they went, down the sunny road.",
          ("pose", "pig1", "idle"), ("pose", "mama", "wave", {"at": "30%"}),
          ("walk", "pig1", 1500, 600, {"at": 0.6, "speed": 135}), ("walk", "pig2", 1540, 610, {"at": 0.9, "speed": 135}), ("walk", "pig3", 1580, 600, {"at": 1.2, "speed": 135}))

    # ---------------------------------------------------------------- 2 straw house
    s = t.scene("The first pig builds a house of straw", "meadow_open", mood="happy", title="The straw house")
    s.prop("b1", "bundle", 420, 640, 1.0, kind="straw")
    s.prop("h1", "house", 930, 600, 1.0, kind="straw", build=0.0)
    s.actor("pig1", "pig", -160, 628, 0.95, **PIG1)
    s.nar("The first little pig walked and walked. Soon, he found a big pile of straw.", ("walk", "pig1", 540, 628, {"speed": 125}))
    s.say("pig1", "Straw is light and easy. I can build my house in no time!", ("pose", "pig1", "cheer"), ("fx", "sparkle", 420, 560, {"at": "30%", "dur": 2.5, "r": 90}))
    s.nar("So he stacked the straw, one bundle at a time, until he had built a little house.",
          ("pose", "pig1", "idle"), ("walk", "pig1", 760, 640, {"at": 0.4, "speed": 150}), ("hide", "b1", {"at": 1.0}),
          ("set", "h1", "build", 1.0, {"at": 1.0, "dur": 4.2}), ("fx", "dust", 930, 600, {"at": 4.6, "dur": 1.0, "size": 1.4}))
    s.nar("Pop! The straw house was ready.", ("pose", "pig1", "cheer"), ("hop", "pig1"), ("fx", "sparkle", 930, 430, {"dur": 2.5, "r": 190}))
    s.say("pig1", "Now I can play all day!", ("pose", "pig1", "jump"), ("fx", "notes", "pig1", 0, {"dur": 3.0}))

    # ---------------------------------------------------------------- 3 stick house
    s = t.scene("The second pig builds a house of sticks", "forest", mood="happy", title="The stick house")
    s.prop("b2", "bundle", 420, 650, 1.0, kind="sticks")
    s.prop("h2", "house", 930, 612, 1.0, kind="sticks", build=0.0)
    s.actor("pig2", "pig", -160, 636, 0.95, **PIG2)
    s.nar("The second little pig walked into the forest. There, he found a pile of sticks.", ("walk", "pig2", 540, 636, {"speed": 125}))
    s.say("pig2", "Sticks are strong, and quick to build with. I will make a house of sticks!", ("pose", "pig2", "cheer"))
    s.nar("Tap, tap, tap! He built his house of sticks.", ("pose", "pig2", "idle"), ("walk", "pig2", 780, 650, {"at": 0.3, "speed": 150}),
          ("hide", "b2", {"at": 0.8}), ("set", "h2", "build", 1.0, {"at": 0.8, "dur": 3.2}), ("fx", "dust", 930, 612, {"at": 3.6, "dur": 1.0, "size": 1.4}))
    s.say("pig2", "My house is done! Time to sing and dance!", ("pose", "pig2", "happy"), ("hop", "pig2", {"at": "50%"}), ("fx", "notes", "pig2", 0, {"dur": 3.5}))

    # ---------------------------------------------------------------- 4 brick house
    s = t.scene("The third pig builds a house of bricks", "meadow", mood="calm", title="The brick house")
    s.prop("b3", "bundle", 420, 640, 1.0, kind="bricks")
    s.prop("h3", "house", 930, 590, 1.0, kind="bricks", build=0.0)
    s.actor("pig3", "pig", -160, 628, 0.95, **PIG3).actor("pig1", "pig", -260, 640, 0.9, show=False, **PIG1).actor("pig2", "pig", -360, 640, 0.9, show=False, **PIG2)
    s.nar("The third little pig was very wise. He found a big pile of bricks.", ("walk", "pig3", 540, 628, {"speed": 125}))
    s.say("pig3", "Bricks are heavy, and this will take a long time. But a brick house is strong!", ("pose", "pig3", "think"))
    s.nar("So he worked, and worked, and worked. Brick by brick, he built his house.",
          ("pose", "pig3", "idle"), ("walk", "pig3", 760, 640, {"at": 0.4, "speed": 150}), ("hide", "b3", {"at": 1.0}),
          ("set", "h3", "build", 1.0, {"at": 1.0, "dur": 6.5}), ("fx", "sweat", "pig3", 0, {"at": 1.2, "dur": 6.0}), ("fx", "dust", 930, 590, {"at": 7.0, "dur": 1.0, "size": 1.4}))
    s.nar("His brothers came by, and they laughed.",
          ("show", "pig1"), ("show", "pig2"), ("walk", "pig1", 520, 640, {"speed": 140}), ("walk", "pig2", 380, 650, {"speed": 140}),
          ("pose", "pig1", "laugh", {"at": 2.2}), ("pose", "pig2", "laugh", {"at": 2.2}), ("pose", "pig3", "idle"))
    s.say("pig1", "Why are you working so hard? Come and play with us!", ("pose", "pig2", "happy"))
    s.say("pig3", "A strong house will keep me safe. I will play when I am done!", ("pose", "pig3", "proud"), ("pose", "pig1", "idle"), ("pose", "pig2", "idle"))
    s.nar("At last, the brick house was finished. It was strong, and warm, and cozy.",
          ("pose", "pig3", "cheer"), ("fx", "sparkle", 930, 430, {"at": 0.4, "dur": 3.5, "r": 200}),
          ("walk", "pig1", -300, 640, {"at": 1.5, "speed": 160}), ("walk", "pig2", -400, 650, {"at": 1.5, "speed": 160}))

    # ---------------------------------------------------------------- 5 the wolf comes: straw
    s = t.scene("The big bad wolf", "meadow_open", mood="sneaky", title="The big bad wolf")
    s.prop("h1", "house", 930, 600, 1.0, kind="straw", build=1.0)
    s.actor("pig1", "pig", 780, 636, 0.95, face=1, **PIG1).actor("wolf", "wolf", -280, 612, 0.88, **WOLF)
    s.nar("One day, a big bad wolf came walking down the road.", ("pose", "pig1", "happy"), ("walk", "wolf", 420, 612, {"speed": 125}), ("pose", "wolf", "sly", {"at": "60%"}))
    s.nar("He saw the little house of straw, and he had a sneaky plan.", ("pose", "pig1", "scared", {"at": "50%"}), ("walk", "wolf", 560, 612, {"speed": 110}))
    s.nar("Knock, knock, knock!", ("sfx", "knock", {"at": 0.15}), ("pose", "wolf", "knock"), ("pose", "pig1", "scared"))
    s.say("wolf", "Little pig, little pig, let me come in!", ("pose", "wolf", "sly"))
    s.say("pig1", "No, no, not by the hair of my chinny chin chin!", ("pose", "pig1", "scared"))
    s.say("wolf", "Then I will huff, and I will puff, and I will blow your house in!", ("pose", "wolf", "sly"), ("cam", 700, 380, 1.12, {"dur": 2.5}))
    s.nar("So the wolf took a big, deep breath. He huffed, and he puffed, and he blew the house down!",
          ("pose", "wolf", "blow", {"at": "25%"}), ("fx", "wind", "wolf", 50, {"at": "30%", "dur": 3.4, "dir": 1, "dx": 70}),
          ("set", "h1", "collapse", 1.0, {"at": "62%", "dur": 1.8, "dir": 1}), ("pose", "pig1", "scared", {"at": "60%"}), ("cam", 640, 360, 1.0, {"at": "75%", "dur": 1.5}), tail=0.8)
    s.say("pig1", "Help! Run, run, run! To my brother's house of sticks!", ("pose", "wolf", "laugh"), ("walk", "pig1", 1500, 628, {"at": 0.9, "speed": 380}))
    s.nar("The little pig ran and ran, as fast as his little legs could go.", ("pose", "wolf", "sly"), ("walk", "wolf", 1500, 612, {"at": 0.4, "speed": 150}))

    # ---------------------------------------------------------------- 6 the wolf comes: sticks
    s = t.scene("The house of sticks", "forest", mood="sneaky", title="The wolf at the stick house")
    s.prop("h2", "house", 930, 612, 1.0, kind="sticks", build=1.0)
    s.actor("pig2", "pig", 800, 650, 0.95, face=1, **PIG2).actor("pig1", "pig", -200, 640, 0.95, **PIG1).actor("wolf", "wolf", -300, 620, 0.88, **WOLF)
    s.nar("The first little pig ran into the forest, all the way to the house of sticks.", ("walk", "pig1", 650, 640, {"speed": 330}))
    s.say("pig1", "Brother, brother! The big bad wolf is coming!", ("pose", "pig1", "scared"), ("pose", "pig2", "surprised"))
    s.say("pig2", "Do not worry. My house is strong. Stay with me!", ("pose", "pig1", "scared"), ("pose", "pig2", "proud"))
    s.nar("But the big bad wolf had followed them.", ("walk", "wolf", 380, 620, {"speed": 125}), ("pose", "wolf", "sly", {"at": "50%"}), ("pose", "pig2", "scared"), ("pose", "pig1", "scared"))
    s.say("wolf", "Little pigs, little pigs, let me come in!", ("pose", "wolf", "sly"))
    s.say("pig2", "No, no, not by the hair of our chinny chin chins!", ("pose", "pig2", "scared"))
    s.say("wolf", "Then I will huff, and I will puff, and I will blow your house in!", ("cam", 700, 390, 1.12, {"dur": 2.5}))
    s.nar("The wolf huffed, and he puffed, and he blew... and the house of sticks fell down, too!",
          ("pose", "wolf", "blow", {"at": "20%"}), ("fx", "wind", "wolf", 50, {"at": "25%", "dur": 3.4, "dir": 1, "dx": 70}),
          ("set", "h2", "collapse", 1.0, {"at": "66%", "dur": 1.8, "dir": 1}), ("cam", 640, 360, 1.0, {"at": "78%", "dur": 1.5}), tail=0.7)
    s.say("pig2", "Quick! Run to our brother's house of bricks!", ("pose", "wolf", "laugh"), ("walk", "pig2", 1500, 650, {"at": 0.6, "speed": 380}), ("walk", "pig1", 1560, 640, {"at": 0.7, "speed": 380}))

    # ---------------------------------------------------------------- 7 the wolf comes: bricks
    s = t.scene("The house of bricks", "meadow", mood="sneaky", title="The wolf at the brick house")
    s.prop("h3", "house", 930, 590, 1.0, kind="bricks", build=1.0)
    s.actor("pig3", "pig", 760, 640, 0.95, face=-1, **PIG3).actor("pig1", "pig", -200, 640, 0.95, **PIG1).actor("pig2", "pig", -300, 650, 0.95, **PIG2)
    s.actor("wolf", "wolf", -300, 618, 0.88, zy=900, flat=True, **WOLF)
    s.nar("The two little pigs ran as fast as they could, all the way to the house of bricks.", ("walk", "pig1", 640, 640, {"speed": 330}), ("walk", "pig2", 540, 650, {"speed": 330}))
    s.say("pig3", "Come in, come in! Hurry!", ("pose", "pig1", "scared"), ("pose", "pig2", "scared"), ("set", "h3", "door", 1.0, {"dur": 0.8}), ("walk", "pig1", 930, 590, {"at": "40%", "speed": 220}), ("walk", "pig2", 930, 590, {"at": "50%", "speed": 220}))
    s.nar("They all ran inside, and they locked the door tight.",
          ("hide", "pig1", {"at": 0.1}), ("hide", "pig2", {"at": 0.4}), ("walk", "pig3", 930, 590, {"speed": 200}), ("hide", "pig3", {"at": 1.4}), ("set", "h3", "door", 0.0, {"at": 1.5, "dur": 0.6}))
    s.nar("Soon, the big bad wolf came to the brick house.", ("walk", "wolf", 470, 618, {"speed": 130}), ("pose", "wolf", "sly", {"at": "60%"}))
    s.say("wolf", "Little pigs, little pigs, let me come in!", ("pose", "wolf", "sly"), ("sfx", "knock", {"at": -0.3}))
    s.say("pig3", "No, no, not by the hair of our chinny chin chins!")
    s.say("wolf", "Then I will huff, and I will puff, and I will blow your house in!", ("cam", 700, 380, 1.12, {"dur": 2.5}))
    s.nar("So the wolf huffed, and he puffed. He huffed, and he puffed some more. But the brick house did not move at all!",
          ("pose", "wolf", "blow", {"at": "10%"}), ("fx", "wind", "wolf", 50, {"at": "12%", "dur": 6.0, "dir": 1, "dx": 70}),
          ("set", "h3", "shake", 1.0, {"at": "20%", "dur": 3.0}), ("set", "h3", "shake", 0.0, {"at": "75%", "dur": 0.1}),
          ("pose", "wolf", "dizzy", {"at": "85%"}), ("fx", "dizzy", "wolf", 0, {"at": "85%", "dur": 4.0}), tail=0.8)
    s.say("wolf", "Oh my! I am so tired. But I have a new plan. I will climb down the chimney!", ("pose", "wolf", "sly"), ("cam", 640, 360, 1.0, {"dur": 1.5}))
    s.nar("And the wolf climbed up, up, up, onto the roof of the brick house.", ("pose", "wolf", "jump", {"at": "20%"}), ("move", "wolf", 1034, 300, {"at": "20%", "dur": 1.6}), ("fx", "mark", "wolf", 0, {"at": "70%", "dur": 2.0, "text": "!"}))

    # ---------------------------------------------------------------- 8 inside
    s = t.scene("The clever pigs and the wolf", "room", mood="tense", title="The wolf in the chimney")
    s.prop("fire", "fireplace", 640, 640, 1.15)
    s.actor("pig1", "pig", 280, 640, 0.95, face=1, **PIG1).actor("pig2", "pig", 420, 650, 0.95, face=1, **PIG2).actor("pig3", "pig", 960, 640, 0.95, face=-1, **PIG3)
    s.actor("wolf", "wolf", 640, -330, 0.9, show=False, **WOLF)
    s.nar("Inside the house, the clever pigs heard a noise on the roof.", ("pose", "pig1", "surprised"), ("pose", "pig2", "surprised"), ("pose", "pig3", "surprised"))
    s.say("pig3", "Quick! He is coming down the chimney! Keep the pot of water bubbling!", ("pose", "pig3", "proud"))
    s.say("pig2", "The water is hot, hot, hot!", ("pose", "pig2", "cheer"), ("pose", "pig1", "cheer"), ("fx", "steam", 640, 440, {"dur": 8.0}))
    s.nar("Down, down, down the chimney slid the wolf... and splash! Right into the pot!",
          ("show", "wolf", {"at": "20%"}), ("pose", "wolf", "scared", {"at": "20%"}), ("move", "wolf", 640, 540, {"at": "30%", "dur": 0.9}), ("hide", "wolf", {"at": "55%"}),
          ("fx", "splash", 640, 545, {"at": "55%", "dur": 1.2}), ("fx", "burst", 640, 300, {"at": "55%", "dur": 2.0, "text": "SPLASH!"}), tail=0.6)
    s.say("wolf", "Yowwww! That is hot!", ("show", "wolf"), ("move", "wolf", 740, 640, {"dur": 0.5}), ("pose", "wolf", "scared"), ("fx", "sweat", "wolf", 0, {"dur": 2.5}), ("pose", "pig1", "laugh"), ("pose", "pig2", "laugh"))
    s.nar("The wolf jumped out of the pot, and he ran away, far over the hills. And he never came back again!",
          ("pose", "pig3", "cheer"), ("walk", "wolf", 1600, 640, {"at": 0.4, "speed": 520}), ("fx", "speed", "wolf", 0, {"at": 0.5, "dur": 2.2, "dir": 1}))

    # ---------------------------------------------------------------- 9 happy ending
    s = t.scene("Happily ever after", "meadow_dusk", mood="triumph", title="Happily ever after")
    s.prop("h3", "house", 930, 590, 1.0, kind="bricks", build=1.0)
    s.prop("pie", "pie", 520, 700, 1.3)
    s.actor("pig1", "pig", 360, 630, 0.95, face=1, **PIG1).actor("pig2", "pig", 560, 650, 0.95, face=1, **PIG2).actor("pig3", "pig", 760, 640, 0.95, face=-1, **PIG3)
    s.nar("The three little pigs were safe and sound. They had a big party in the strong brick house.", ("pose", "pig1", "cheer"), ("pose", "pig2", "cheer"), ("pose", "pig3", "cheer"), ("fx", "confetti", 0, 0, {"dur": 20.0}))
    s.say("pig1", "I am sorry I did not work hard, brother!", ("pose", "pig1", "sad"), ("pose", "pig2", "idle"), ("pose", "pig3", "idle"))
    s.say("pig3", "That is all right. Now we all have a strong, safe home!", ("pose", "pig3", "happy"), ("pose", "pig1", "happy"), ("fx", "hearts", "pig3", 0, {"dur": 3.5}))
    s.say("pig2", "Hooray for the brick house! Let us all have some pie!", ("pose", "pig2", "jump"), ("pose", "pig1", "jump"), ("pose", "pig3", "jump"))
    s.nar("And they all lived happily ever after.", ("pose", "pig1", "happy"), ("pose", "pig2", "happy"), ("pose", "pig3", "happy"), ("fx", "sparkle", 560, 460, {"dur": 4.0, "r": 330}), tail=0.8)

    _outro(t, "Remember, little ones: if you work hard and plan well, you can build something strong!", caption="Work hard, plan well, build strong!")
    return t


# ================================================================================================ the tortoise and the hare
BEAR_J = dict(fur="#8B5A2B", extra="tie", outfit="#E2574C", hat_kind="cap", hat_color="#3E8EDE")


def tortoise_and_hare(lang="en"):
    t = Tale("tale-tortoise-and-hare", "The Tortoise and the Hare | Fairy Tale Story for Kids | Bibi Buzz TV",
             "Slow and steady wins the race! Watch the classic fable of The Tortoise and the Hare: a speedy hare boasts that nobody can beat him, "
             "but a slow, kind tortoise has a plan. A colorful animated story in simple English for toddlers and preschoolers.",
             TAGS + ["tortoise and the hare", "the tortoise and the hare", "slow and steady wins the race", "aesop fables"],
             {"nar": NAR, "hare": ("en-US-EricNeural", "+2%", "+6Hz"), "tort": ("en-US-ChristopherNeural", "-16%", "-4Hz"),
              "bear": (GUY, "-8%", "-10Hz"), "pig1": (ANA, "-4%", "+18Hz"), "pig2": (ANA, "-4%", "+8Hz"), "pig3": (ANA, "-6%", "+0Hz")}, lang=lang)
    t.bubble_tint = {"hare": "#FFF0DC", "tort": "#E2F7DC", "bear": "#EADBC8", "pig1": "#FFE3E0", "pig2": "#DDECFF", "pig3": "#DDF5DE"}
    t.cover = dict(bg="race", title=("THE TORTOISE", "AND THE HARE"), size=106, gap=104,
                   props=[("fin", "finish_line", 900, 650, 0.9, {})],
                   actors=[("hare", "hare", 300, 708, 1.34, 1, "sly", {}), ("tort", "tortoise", 880, 706, 2.05, -1, "happy", {"hold": "medal"})])
    _intro(t, ("THE TORTOISE", "AND THE HARE"), "Today's story is... The Tortoise and the Hare!")

    # ---------------------------------------------------------------- 1 boastful hare
    s = t.scene("A boastful hare", "meadow_open", mood="happy", title="A boastful hare")
    s.actor("bear", "bear", 110, 618, 0.95, face=1, **BEAR_J).actor("pig1", "pig", 255, 636, 0.85, face=1, **PIG1).actor("pig2", "pig", 375, 644, 0.85, face=1, **PIG2)
    s.actor("hare", "hare", 600, 620, 1.0, face=-1).actor("tort", "tortoise", 1450, 640, 1.15, face=-1)
    s.nar("Once upon a time, in a sunny green meadow, there lived a very fast hare.", ("pose", "hare", "proud"))
    s.say("hare", "I am the fastest animal in the whole wide world!", ("pose", "hare", "cheer"), ("hop", "hare", {"at": "60%"}))
    s.say("hare", "Nobody can run as fast as me! Zoom, zoom, zoom!", ("walk", "hare", 420, 620, {"speed": 520, "keepface": True}), ("walk", "hare", 560, 620, {"speed": 520}), ("fx", "dust", 500, 620, {"at": 0.2, "dur": 1.0}))
    s.nar("In the same meadow, there lived a slow and gentle tortoise.", ("pose", "hare", "idle"), ("face", "hare", -1, {"at": 1.6}), ("walk", "tort", 1070, 640, {"fit": True, "pose": "walk"}))
    s.say("tort", "Hello, Hare. I may be slow, but I never give up.", ("pose", "tort", "happy"), ("pose", "hare", "sly"))
    s.say("hare", "Ha ha ha! You? Slow, slow tortoise! You could never beat me!", ("pose", "hare", "laugh"), ("pose", "pig1", "surprised"), ("pose", "pig2", "surprised"), ("pose", "tort", "idle"))
    s.say("tort", "Then let us have a race, and we will see.", ("pose", "tort", "proud"), ("pose", "hare", "idle"))
    s.say("hare", "A race? That is easy! I accept!", ("pose", "hare", "cheer"), ("hop", "hare", {"at": "50%"}))
    s.nar("All the animals came to watch the big race.", ("pose", "pig1", "cheer"), ("pose", "pig2", "cheer"), ("pose", "bear", "wave"), ("pose", "tort", "idle"), ("pose", "hare", "proud"))

    # ---------------------------------------------------------------- 2 ready set go
    s = t.scene("Ready, set, go!", "race", mood="happy", title="Ready, set, go!")
    s.prop("start", "start_line", 700, 640, 0.8)
    s.actor("bear", "bear", 280, 640, 0.9, face=1, hold="flag", **BEAR_J).actor("pig1", "pig", 120, 660, 0.8, face=1, **PIG1)
    s.actor("hare", "hare", 600, 646, 0.95, face=1).actor("tort", "tortoise", 700, 664, 1.1, face=1)
    s.nar("The race began at the starting line.", ("pose", "hare", "sly"), ("pose", "pig1", "cheer"))
    s.say("bear", "On your mark... get set...", ("sfx", "beep3", {"at": 0.0}), ("pose", "bear", "wave"), ("pose", "hare", "idle"))
    s.say("bear", "GO!", ("pose", "bear", "cheer"), ("fx", "burst", 640, 250, {"dur": 1.6, "text": "GO!", "color": "#3DB54A"}), tail=0.2)
    s.nar("Whoosh! The hare shot off like a rocket. And the tortoise? He took one slow step, and then another.",
          ("walk", "hare", 1600, 646, {"speed": 700}), ("fx", "dust", 640, 646, {"dur": 1.0}), ("fx", "speed", "hare", 0, {"dur": 1.2, "dir": 1}),
          ("walk", "tort", 900, 664, {"fit": True, "pose": "walk"}), ("pose", "bear", "cheer"))

    # ---------------------------------------------------------------- 3 hare dashes ahead
    s = t.scene("The hare dashes ahead", "race", world=2800, mood="chase", title="The hare dashes ahead", drift=0.0)
    s.actor("hare", "hare", 200, 646, 1.0, face=1)
    s.wait(0.1, ("follow", "hare", 260, 1.0, {"dur": 3600}))
    s.nar("The hare ran fast, faster, fastest! The wind blew his ears back.", ("walk", "hare", 1500, 646, {"fit": True, "pose": "run"}), ("fx", "speed", "hare", 0, {"dur": 9.0, "dir": 1}))
    s.nar("Soon, he was far, far ahead of the tortoise.", ("walk", "hare", 2300, 646, {"fit": True, "pose": "run"}), ("fx", "speed", "hare", 0, {"dur": 9.0, "dir": 1}))
    s.say("hare", "I am so far ahead! The tortoise is just a tiny dot!", ("face", "hare", -1), ("pose", "hare", "laugh"), ("fx", "dust", 2300, 646, {"dur": 1.0}))
    s.say("hare", "I have plenty of time for a little nap.", ("pose", "hare", "sly"), ("face", "hare", 1))

    # ---------------------------------------------------------------- 4 the nap
    s = t.scene("A little nap", "race", mood="calm", title="A little nap")
    s.prop("tree", "bigtree", 900, 620, 1.0)
    s.actor("hare", "hare", -150, 650, 1.0, face=1, zy=700)
    s.nar("The hare found a big, shady tree. He yawned a great big yawn.", ("walk", "hare", 790, 650, {"fit": True, "pose": "walk"}), ("sfx", "yawn", {"at": "60%"}))
    s.say("hare", "I will rest my eyes for just one little minute.", ("pose", "hare", "tired"), ("face", "hare", 1))
    s.nar("But the hare fell fast asleep. Zzzzz.", ("pose", "hare", "nap"), ("fx", "zzz", "hare", 0, {"dur": 8.0}), ("cam", 760, 420, 1.14, {"dur": 3.0}))
    s.wait(3.5, ("fx", "zzz", "hare", 0, {"dur": 6.0}), ("sfx", "snore", {"at": 0.2}))

    # ---------------------------------------------------------------- 5 slow and steady
    s = t.scene("Slow and steady", "race", world=3600, mood="calm", title="Slow and steady", drift=0.0)
    s.prop("tree", "bigtree", 1560, 620, 1.0)
    s.actor("hare", "hare", 1480, 650, 1.0, face=1, zy=640).actor("tort", "tortoise", 300, 668, 1.2, face=1)
    s.wait(0.1, ("pose", "hare", "nap"), ("follow", "tort", 220, 1.0, {"dur": 3600}), ("fx", "zzz", "hare", 0, {"dur": 90.0}))
    s.nar("Meanwhile, the tortoise kept on walking. Step, step, step.", ("walk", "tort", 700, 668, {"fit": True, "pose": "walk"}))
    s.say("tort", "Slow and steady. Slow and steady.", ("walk", "tort", 1000, 668, {"fit": True, "pose": "walk"}), ("pose", "tort", "happy"))
    s.nar("The sun was hot, and the road was long. But the tortoise did not stop.", ("walk", "tort", 1300, 668, {"fit": True, "pose": "walk"}), ("fx", "sweat", "tort", 0, {"dur": 6.0}))
    s.nar("Step by step, he came to the big tree. And there was the hare, fast asleep!", ("walk", "tort", 1400, 668, {"fit": True, "pose": "walk"}), ("sfx", "snore", {"at": "70%"}))
    s.say("tort", "Shh... Let us not wake him.", ("walk", "tort", 1580, 668, {"fit": True, "pose": "walk"}))
    s.nar("The tortoise tiptoed past the sleeping hare, and he kept going, and going, and going.", ("walk", "tort", 2300, 668, {"fit": True, "pose": "walk"}))
    s.nar("Far, far away, he could see the finish line.", ("walk", "tort", 2900, 668, {"fit": True, "pose": "walk"}), ("fx", "sparkle", 3300, 420, {"at": "30%", "dur": 4.0, "r": 120}))
    s.prop("fin", "finish_line", 3320, 690, 0.8)

    # ---------------------------------------------------------------- 6 hare wakes
    s = t.scene("The hare wakes up", "race", mood="tense", title="The hare wakes up")
    s.prop("tree", "bigtree", 900, 620, 1.0)
    s.actor("hare", "hare", 790, 650, 1.0, face=1, zy=700)
    s.nar("At last, the hare woke up. He stretched, and he rubbed his eyes.", ("pose", "hare", "nap"), ("pose", "hare", "idle", {"at": "50%"}), ("sfx", "yawn", {"at": 0.1}))
    s.say("hare", "Oh no! What time is it? Where is the tortoise?", ("pose", "hare", "surprised"), ("fx", "mark", "hare", 0, {"dur": 2.5, "text": "?"}))
    s.nar("The hare looked far down the road, and he saw the tortoise, almost at the finish line!", ("pose", "hare", "scared"), ("fx", "mark", "hare", 0, {"at": "50%", "dur": 2.5, "text": "!"}))
    s.say("hare", "I must run! Faster, faster, faster!", ("walk", "hare", 1700, 650, {"at": "72%", "speed": 800}), ("fx", "speed", "hare", 0, {"at": "72%", "dur": 2.0, "dir": 1}), ("fx", "dust", 790, 650, {"at": "72%", "dur": 1.0}))

    # ---------------------------------------------------------------- 7 finish line
    s = t.scene("The finish line", "race", mood="chase", title="The finish line")
    s.prop("fin", "finish_line", 620, 640, 0.8)
    s.actor("bear", "bear", 1010, 628, 0.9, face=-1, **BEAR_J).actor("pig1", "pig", 1110, 650, 0.85, face=-1, **PIG1).actor("pig2", "pig", 1195, 660, 0.85, face=-1, **PIG2)
    s.actor("tort", "tortoise", -200, 664, 1.1, face=1).actor("hare", "hare", -400, 650, 0.95, face=1)
    s.nar("Everybody cheered as the tortoise came closer to the finish line.", ("walk", "tort", 380, 664, {"fit": True, "pose": "walk"}), ("pose", "pig1", "cheer"), ("pose", "pig2", "cheer"), ("pose", "bear", "cheer"))
    s.say("pig1", "Go, Tortoise, go!", ("walk", "tort", 470, 664, {"fit": True, "pose": "walk"}))
    s.say("pig2", "You can do it!", ("walk", "tort", 540, 664, {"fit": True, "pose": "walk"}))
    s.nar("Just then, the hare came running, as fast as the wind!", ("walk", "hare", 330, 650, {"at": 0.2, "speed": 800, "pose": "run"}), ("walk", "tort", 590, 664, {"fit": True, "pose": "walk"}), ("pose", "pig1", "scared"), ("pose", "pig2", "scared"), ("fx", "speed", "hare", 0, {"at": 0.2, "dur": 1.5, "dir": 1}))
    s.nar("But it was too late! The tortoise crossed the finish line first!", ("walk", "tort", 800, 664, {"speed": 140}), ("set", "fin", "tape", 1.0, {"at": 0.9, "dur": 0.6}), ("fx", "confetti", 0, 0, {"at": 0.9, "dur": 30.0}), ("pose", "pig1", "cheer"), ("pose", "pig2", "cheer"), ("walk", "hare", 560, 650, {"speed": 300}))
    s.nar("The hare skidded to a stop. He had lost the race.", ("pose", "hare", "sad"), ("fx", "dust", "hare", 0, {"dur": 1.0}), ("pose", "tort", "cheer"), tail=0.8)

    # ---------------------------------------------------------------- 8 winner
    s = t.scene("The winner", "meadow_open", mood="triumph", title="The winner")
    s.actor("tort", "tortoise", 660, 650, 1.35, face=-1, hold="medal").actor("hare", "hare", 290, 630, 1.0, face=1)
    s.actor("bear", "bear", 960, 622, 0.95, face=-1, **BEAR_J).actor("pig1", "pig", 1090, 640, 0.85, face=-1, **PIG1).actor("pig2", "pig", 1190, 650, 0.85, face=-1, **PIG2)
    s.say("bear", "The winner of the race is... the tortoise!", ("pose", "tort", "cheer", {"at": "70%"}), ("pose", "hare", "sad"), ("fx", "sparkle", 660, 420, {"at": "70%", "dur": 4.0, "r": 200}), ("sfx", "tada", {"at": "70%"}))
    s.say("hare", "I am sorry I laughed at you, Tortoise. You are wonderful.", ("pose", "hare", "sad"), ("pose", "tort", "happy"), ("pose", "bear", "idle"))
    s.say("tort", "Thank you, Hare. Let us be friends.", ("pose", "tort", "proud"), ("pose", "hare", "happy"), ("fx", "hearts", "tort", 0, {"at": "50%", "dur": 4.0}))
    s.say("tort", "I just kept going, and I never gave up.", ("pose", "tort", "happy"), ("pose", "hare", "idle"))
    s.nar("From that day on, the hare never boasted again. And the two animals were the best of friends.", ("pose", "hare", "cheer"), ("pose", "tort", "happy"), ("pose", "pig1", "cheer"), ("pose", "pig2", "cheer"), ("fx", "sparkle", 660, 420, {"dur": 5.0, "r": 330}), tail=0.8)

    _outro(t, "Remember, little ones: slow and steady wins the race. Never give up!", caption="Slow and steady wins the race!")
    return t


# ================================================================================================ goldilocks and the three bears
PAPA = dict(fur="#7A4A25", extra="tie", outfit="#3E8EDE")
MAMA_B = dict(fur="#A8683A", hat_kind="bonnet")
BABY = dict(fur="#C98A52", hat_kind="cap", hat_color="#FFD21F")
GOLD = dict(dress="#6CB7FF", hair="#FFC83D")


def goldilocks(lang="en"):
    t = Tale("tale-goldilocks", "Goldilocks and the Three Bears | Fairy Tale Story for Kids | Bibi Buzz TV",
             "Too hot, too cold, just right! Watch the classic fairy tale of Goldilocks and the Three Bears: a curious little girl finds a cozy cottage, "
             "tries the porridge, the chairs and the beds, and meets Papa Bear, Mama Bear and Baby Bear. A colorful animated story in simple English for toddlers and preschoolers.",
             TAGS + ["goldilocks and the three bears", "goldilocks", "three bears", "too hot too cold just right"],
             {"nar": NAR, "gold": (ANA, "-4%", "+6Hz"), "papa": (GUY, "-10%", "-14Hz"), "mama": (ARIA, "-4%", "+0Hz"), "baby": (ANA, "-2%", "+22Hz")}, lang=lang)
    t.bubble_tint = {"gold": "#FFF5C8", "papa": "#DCE9FF", "mama": "#FFE3EE", "baby": "#FFF0C8"}
    t.cover = dict(bg="meadow", title=("GOLDILOCKS", "& THE 3 BEARS"), size=112, gap=112,
                   actors=[("gold", "girl", 300, 706, 1.6, 1, "surprised", dict(GOLD, hold="basket")), ("papa", "bear", 700, 710, 1.42, -1, "happy", PAPA),
                           ("mama", "bear", 915, 714, 1.28, -1, "happy", MAMA_B), ("baby", "bear", 1100, 716, 1.0, -1, "cheer", BABY)])
    _intro(t, ("GOLDILOCKS", "& THE 3 BEARS"), "Today's story is... Goldilocks and the Three Bears!")

    # ---------------------------------------------------------------- 1 the bears' cottage
    s = t.scene("The three bears", "meadow", mood="happy", title="The three bears")
    s.prop("home", "cottage", 340, 566, 1.0, wall="#FFE9C8", roof="#8E5A3A")
    s.actor("papa", "bear", 760, 620, 1.2, face=-1, **PAPA).actor("mama", "bear", 930, 630, 1.0, face=-1, **MAMA_B).actor("baby", "bear", 1080, 640, 0.72, face=-1, **BABY)
    s.nar("Once upon a time, three bears lived in a little house in the woods. There was Papa Bear, Mama Bear, and Baby Bear.",
          ("pose", "papa", "wave", {"at": "34%"}), ("pose", "papa", "idle", {"at": "50%"}), ("pose", "mama", "wave", {"at": "58%"}), ("pose", "mama", "idle", {"at": "74%"}), ("pose", "baby", "wave", {"at": "82%"}))
    s.say("mama", "Breakfast is ready, my dears!", ("pose", "mama", "happy"), ("pose", "baby", "idle"))
    s.say("papa", "Oh dear. This porridge is much too hot to eat!", ("pose", "papa", "blow"), ("fx", "steam", "papa", 0, {"dur": 4.0}))
    s.say("baby", "Let us go for a walk, while it cools down!", ("pose", "papa", "idle"), ("pose", "baby", "cheer"), ("hop", "baby", {"at": "50%"}))
    s.nar("So the three bears went for a walk in the woods.", ("pose", "baby", "idle"), ("walk", "papa", 1500, 620, {"at": 0.5, "speed": 130}), ("walk", "mama", 1500, 630, {"at": 0.7, "speed": 130}), ("walk", "baby", 1500, 640, {"at": 0.9, "speed": 130}))

    # ---------------------------------------------------------------- 2 goldilocks in the forest
    s = t.scene("Goldilocks", "forest", mood="calm", title="Goldilocks")
    s.actor("gold", "girl", -150, 636, 1.0, hold="basket", **GOLD)
    s.nar("Just then, a little girl named Goldilocks came walking through the forest.", ("walk", "gold", 540, 636, {"fit": True, "pose": "walk"}), ("fx", "leaves", 0, 0, {"dur": 60.0}))
    s.say("gold", "What a lovely day! I will pick some pretty flowers.", ("pose", "gold", "happy"), ("fx", "sparkle", "gold", 0, {"dur": 3.5, "r": 100}))
    s.nar("She walked and walked, until she saw a little house.", ("pose", "gold", "idle"), ("walk", "gold", 1250, 636, {"fit": True, "pose": "walk"}))

    # ---------------------------------------------------------------- 3 the door
    s = t.scene("A little house", "meadow", mood="calm", title="A little house")
    s.prop("home", "cottage", 900, 566, 1.05, wall="#FFE9C8", roof="#8E5A3A")
    s.actor("gold", "girl", -150, 628, 1.0, hold="basket", **GOLD)
    s.nar("Goldilocks went up to the little door. Knock, knock, knock!", ("walk", "gold", 835, 628, {"dur": 1.5}), ("sfx", "knock", {"at": "55%"}), ("pose", "gold", "knock", {"at": "55%"}))
    s.say("gold", "Hello? Is anybody home?", ("pose", "gold", "idle"))
    s.nar("But nobody answered. The door was open, just a little bit.", ("set", "home", "door", 1.0, {"at": "50%", "dur": 1.2}), ("pose", "gold", "think"))
    s.say("gold", "I will just take a tiny peek inside.", ("pose", "gold", "sly"), ("hold", "gold", None))
    s.nar("And she walked right in.", ("walk", "gold", 905, 606, {"dur": 0.9}), ("hide", "gold", {"at": 0.95}), ("set", "home", "door", 0.0, {"at": 1.4, "dur": 0.6}))

    # ---------------------------------------------------------------- 4 the porridge
    s = t.scene("Three bowls of porridge", "room", mood="happy", title="Three bowls of porridge")
    s.prop("tbl", "table", 700, 650, 1.0)
    s.actor("gold", "girl", -100, 660, 1.0, **GOLD)
    s.nar("Inside, there was a big table, and on the table, three bowls of porridge.", ("walk", "gold", 330, 660, {"fit": True, "pose": "walk"}), ("fx", "steam", 580, 520, {"dur": 40.0}), ("fx", "steam", 700, 520, {"dur": 40.0}), ("fx", "steam", 808, 520, {"dur": 40.0}))
    s.say("gold", "Yum! I am so hungry!", ("pose", "gold", "happy"), ("walk", "gold", 440, 660, {"at": "60%", "speed": 120}), ("hold", "gold", "spoon", {"at": "60%"}))
    s.nar("First, she tried the big bowl.", ("pose", "gold", "eat"), ("sfx", "munch", {"at": 0.5}))
    s.say("gold", "Ouch! This porridge is too hot!", ("pose", "gold", "scared"), ("fx", "sweat", "gold", 0, {"dur": 3.0}))
    s.nar("Then, she tried the middle bowl.", ("pose", "gold", "eat"), ("walk", "gold", 560, 660, {"speed": 150}), ("sfx", "munch", {"at": 1.2}))
    s.say("gold", "Brrr! This porridge is too cold!", ("pose", "gold", "sad"))
    s.nar("Then, she tried the little bowl.", ("pose", "gold", "eat"), ("walk", "gold", 660, 660, {"speed": 150}), ("sfx", "munch", {"at": 1.0}))
    s.say("gold", "Mmm! This porridge is just right!", ("pose", "gold", "happy"), ("fx", "sparkle", "gold", 0, {"dur": 3.0, "r": 110}))
    s.nar("And she ate it all up!", ("pose", "gold", "eat"), ("set", "tbl", "bowl3", 0.0, {"at": 0.4, "dur": 2.0}), ("sfx", "gulp", {"at": 2.0}), tail=0.6)

    # ---------------------------------------------------------------- 5 the chairs
    s = t.scene("Three chairs", "room", mood="happy", title="Three chairs")
    s.prop("c1", "chair", 380, 650, 1.0, size="big").prop("c2", "chair", 640, 650, 1.0, size="mid").prop("c3", "chair", 900, 650, 1.0, size="small", broken=0.0)
    s.actor("gold", "girl", -100, 676, 1.0, zy=800, **GOLD)
    s.nar("Next, Goldilocks saw three chairs by the window.", ("walk", "gold", 220, 676, {"fit": True, "pose": "walk"}))
    s.say("gold", "I am so tired. I think I will sit down.", ("pose", "gold", "tired"))
    s.nar("First, she sat in the big chair.", ("walk", "gold", 380, 668, {"dur": 1.0}), ("pose", "gold", "sit@117", {"at": "72%"}))
    s.say("gold", "Oh, this chair is too hard!", ("pose", "gold", "sit@117+sad"))
    s.nar("Then, she sat in the middle chair.", ("pose", "gold", "idle"), ("walk", "gold", 640, 668, {"at": 0.35, "dur": 1.2}), ("pose", "gold", "sit@84", {"at": "78%"}))
    s.say("gold", "Oh, this chair is too soft!", ("pose", "gold", "sit@84+sad"))
    s.nar("Then, she sat in the little chair.", ("pose", "gold", "idle"), ("walk", "gold", 900, 668, {"at": 0.35, "dur": 1.2}), ("pose", "gold", "sit@55", {"at": "78%"}))
    s.say("gold", "Ahh! This chair is just right!", ("pose", "gold", "sit@55+happy"))
    s.nar("But oh no! Crack! The little chair broke into pieces!", ("set", "c3", "broken", 1.0, {"at": "55%", "dur": 0.5}), ("fx", "burst", 930, 290, {"at": "55%", "dur": 2.0, "text": "CRACK!"}), ("pose", "gold", "dizzy", {"at": "62%"}), ("fx", "dizzy", "gold", 0, {"at": "62%", "dur": 3.0}))
    s.say("gold", "Oh dear! I am so sorry, little chair.", ("pose", "gold", "sad"), tail=0.6)

    # ---------------------------------------------------------------- 6 the beds
    s = t.scene("Three beds", "room_night", mood="night", title="Three beds")
    s.prop("b1", "bed", 280, 660, 1.0, size="big").prop("b2", "bed", 640, 660, 1.0, size="mid").prop("b3", "bed", 1010, 660, 1.0, size="small", girl=0.0)
    s.actor("gold", "girl", -100, 676, 1.0, zy=800, **GOLD)
    s.nar("Now Goldilocks was very sleepy. Upstairs, she found three beds.", ("walk", "gold", 200, 676, {"fit": True, "pose": "walk"}), ("pose", "gold", "tired", {"at": "70%"}))
    s.say("gold", "I will try the big bed first. Oh, it is too hard!", ("pose", "gold", "sad"), ("walk", "gold", 330, 676, {"speed": 100}))
    s.say("gold", "This one is too soft!", ("walk", "gold", 650, 676, {"speed": 200}), ("pose", "gold", "sad"))
    s.say("gold", "Ahh! This little bed is just right!", ("walk", "gold", 960, 676, {"speed": 220}), ("pose", "gold", "happy"))
    s.nar("She lay down, and she closed her eyes.", ("walk", "gold", 1000, 676, {"dur": 0.5}), ("hop", "gold", {"at": "30%"}), ("pose", "gold", "sleep", {"at": "45%"}), ("hide", "gold", {"at": "58%"}), ("set", "b3", "girl", 1.0, {"at": "58%", "dur": 0.1}), ("fx", "zzz", 990, 520, {"at": "62%", "dur": 12.0}), ("cam", 900, 440, 1.14, {"at": "40%", "dur": 3.0}))
    s.wait(3.5, ("sfx", "snore", {"at": 0.2}), ("fx", "zzz", 990, 520, {"dur": 6.0}))

    # ---------------------------------------------------------------- 7 the bears come home
    s = t.scene("Somebody has been eating my porridge", "room", mood="sneaky", title="Somebody has been eating my porridge")
    s.prop("tbl", "table", 640, 650, 1.0, bowl3=0.0)
    s.actor("papa", "bear", -200, 640, 1.2, **PAPA).actor("mama", "bear", -360, 650, 1.0, **MAMA_B).actor("baby", "bear", -480, 660, 0.72, **BABY)
    s.nar("Soon, the three bears came home from their walk.", ("walk", "papa", 360, 640, {"fit": True, "pose": "walk"}), ("walk", "mama", 190, 650, {"fit": True, "pose": "walk"}), ("walk", "baby", 880, 660, {"fit": True, "pose": "walk"}), ("face", "baby", -1, {"at": "90%"}))
    s.say("papa", "Somebody has been eating my porridge!", ("pose", "papa", "surprised"), ("face", "papa", 1))
    s.say("mama", "Somebody has been eating my porridge, too!", ("pose", "mama", "surprised"), ("face", "mama", 1), ("pose", "papa", "idle"))
    s.say("baby", "Somebody has been eating my porridge, and it is all gone!", ("pose", "baby", "sad"), ("pose", "mama", "idle"), ("fx", "sweat", "baby", 0, {"dur": 3.0}))

    # ---------------------------------------------------------------- 8 chairs again
    s = t.scene("Somebody has been sitting in my chair", "room", mood="sneaky", title="Somebody has been sitting in my chair")
    s.prop("c1", "chair", 440, 650, 1.0, size="big").prop("c2", "chair", 680, 650, 1.0, size="mid").prop("c3", "chair", 920, 650, 1.0, size="small", broken=1.0)
    s.actor("papa", "bear", 250, 640, 1.2, face=1, **PAPA).actor("mama", "bear", 815, 656, 1.0, face=1, **MAMA_B).actor("baby", "bear", 1120, 664, 0.72, face=-1, **BABY)
    s.say("papa", "Somebody has been sitting in my chair!", ("pose", "papa", "surprised"), ("fx", "mark", "papa", 0, {"dur": 2.0, "text": "!"}))
    s.say("mama", "Somebody has been sitting in my chair, too!", ("pose", "mama", "surprised"), ("pose", "papa", "idle"))
    s.say("baby", "Somebody has been sitting in my chair, and it is broken!", ("pose", "baby", "sad"), ("pose", "mama", "idle"), ("fx", "sweat", "baby", 0, {"dur": 3.0}))

    # ---------------------------------------------------------------- 9 beds again
    s = t.scene("Somebody has been sleeping in my bed", "room_night", mood="sneaky", title="Somebody has been sleeping in my bed")
    s.prop("b1", "bed", 280, 660, 1.0, size="big").prop("b2", "bed", 640, 660, 1.0, size="mid").prop("b3", "bed", 1010, 660, 1.0, size="small", girl=1.0)
    s.actor("papa", "bear", 160, 640, 1.2, face=1, zy=900, **PAPA).actor("mama", "bear", 520, 656, 1.0, face=1, zy=900, **MAMA_B).actor("baby", "bear", 860, 664, 0.72, face=1, zy=900, **BABY)
    s.actor("gold", "girl", 1010, 676, 1.0, show=False, zy=950, **GOLD)
    s.say("papa", "Somebody has been sleeping in my bed!", ("pose", "papa", "surprised"))
    s.say("mama", "Somebody has been sleeping in my bed, too!", ("pose", "mama", "surprised"), ("pose", "papa", "idle"))
    s.say("baby", "Somebody has been sleeping in my bed, and she is still there!", ("pose", "baby", "surprised"), ("pose", "mama", "idle"), ("fx", "mark", "baby", 0, {"at": "70%", "dur": 2.0, "text": "!"}), ("sfx", "snore", {"at": 0.2}))
    s.nar("Goldilocks woke up with a start. And she saw three bears!", ("set", "b3", "girl", 0.0, {"at": "45%", "dur": 0.1}), ("show", "gold", {"at": "45%"}), ("pose", "gold", "scared", {"at": "45%"}), ("hop", "gold", {"at": "45%"}), ("face", "gold", -1), ("pose", "baby", "surprised"))
    s.say("gold", "Oh my! Help! I am so sorry!", ("pose", "gold", "scared"), ("walk", "gold", 1500, 676, {"at": 1.0, "speed": 420}), ("pose", "papa", "surprised"), ("pose", "mama", "surprised"))

    # ---------------------------------------------------------------- 10 goodbye
    s = t.scene("Goodbye, Goldilocks", "meadow", mood="triumph", title="Goodbye, Goldilocks")
    s.prop("home", "cottage", 360, 566, 1.0, wall="#FFE9C8", roof="#8E5A3A")
    s.actor("papa", "bear", 760, 620, 1.2, face=1, **PAPA).actor("mama", "bear", 930, 630, 1.0, face=1, **MAMA_B).actor("baby", "bear", 1080, 640, 0.72, face=1, **BABY)
    s.actor("gold", "girl", 480, 636, 0.9, face=1, **GOLD)
    s.nar("Goldilocks ran out of the house, and all the way home. She never went into somebody's house without asking again.", ("walk", "gold", 1500, 636, {"speed": 330}), ("pose", "papa", "wave"), ("pose", "mama", "wave"), ("pose", "baby", "wave"))
    s.say("baby", "Come back and play with us one day!", ("pose", "baby", "cheer"), ("hop", "baby", {"at": "50%"}), ("pose", "papa", "happy"), ("pose", "mama", "happy"))
    s.nar("And the three bears had a new bowl of porridge, and they ate it up, just right.", ("pose", "papa", "eat"), ("pose", "mama", "eat"), ("pose", "baby", "eat"), ("fx", "hearts", "baby", 0, {"dur": 4.0}), tail=0.8)

    _outro(t, "Remember, little ones: always ask before you use someone else's things.", caption="Always ask before you use others' things!")
    return t


# ================================================================================================ little red riding hood
RED_C = dict(dress="#FFFFFF", hair="#7B4A2A", hood="#E2574C")
MAMA_R = dict(dress="#5BC27A", hair="#6B3E1E")
GRAN = dict(dress="#B58CFF", hair="#E4E4EC", granny="#FF9DB0")
WOODC = dict(fur="#8B5A2B", extra="tie", outfit="#3DB54A", hat_kind="cap", hat_color="#8B4F26")
NIGHTCAP = dict(fur="#8E9AB0", cap="#F3E9FF", glasses=True)
GRANNY_HOUSE = dict(wall="#EAF4FF", roof="#7B5EA7")


def red_riding_hood(lang="en"):
    t = Tale("tale-red-riding-hood", "Little Red Riding Hood | Fairy Tale Story for Kids | Bibi Buzz TV",
             "Stay on the path! Watch the classic fairy tale of Little Red Riding Hood and the big gray wolf: a little girl in a bright red hood takes a basket of cake "
             "to her grandma, and meets a sneaky wolf in the forest. A gentle, colorful animated story in simple English for toddlers and preschoolers.",
             TAGS + ["little red riding hood", "red riding hood", "big bad wolf", "grandma and the wolf"],
             {"nar": NAR, "red": (ANA, "-2%", "+12Hz"), "mama": (ARIA, "-4%", "+0Hz"), "granny": (ARIA, "-14%", "-16Hz"),
              "wolf": (GUY, "-10%", "-6Hz"), "wolfg": (GUY, "-2%", "+34Hz"), "wood": ("en-US-ChristopherNeural", "-6%", "-8Hz")}, lang=lang)
    t.bubble_tint = {"red": "#FFE0DC", "mama": "#DDF5E4", "granny": "#EDE3FF", "wolf": "#E8ECF6", "wolfb": "#E8ECF6", "wood": "#EADBC8"}
    t.cover = dict(bg="meadow", title=("LITTLE RED", "RIDING HOOD"), size=112, gap=110,
                   actors=[("red", "girl", 330, 706, 1.7, 1, "happy", dict(RED_C, hold="basket")), ("wolf", "wolf", 930, 712, 1.42, -1, "sly", WOLF)])
    _intro(t, ("LITTLE RED", "RIDING HOOD"), "Today's story is... Little Red Riding Hood!")

    # ---------------------------------------------------------------- 1 mama and little red
    s = t.scene("Little Red and Mama", "meadow", mood="happy", title="Little Red Riding Hood")
    s.prop("home", "cottage", 300, 566, 0.95)
    s.actor("mama", "girl", 650, 620, 1.2, face=-1, **MAMA_R).actor("red", "girl", 880, 636, 1.05, face=-1, **RED_C)
    s.nar("Once upon a time, a little girl lived in a small house, near a big green forest.", ("pose", "red", "happy"), ("pose", "mama", "happy"))
    s.nar("She always wore a bright red hood, so everybody called her Little Red Riding Hood.", ("pose", "red", "cheer"), ("hop", "red", {"at": "50%"}), ("fx", "sparkle", "red", 0, {"at": "40%", "dur": 3.0, "r": 110}))
    s.say("mama", "Little Red, Grandma is not feeling well today.", ("pose", "red", "idle"), ("pose", "mama", "sad"))
    s.say("mama", "Please take her this basket of cake and honey.", ("pose", "mama", "happy"), ("hold", "red", "basket", {"at": "30%"}), ("pose", "red", "happy", {"at": "30%"}))
    s.say("mama", "Walk straight along the path, and do not talk to strangers!", ("pose", "mama", "proud"), ("fx", "mark", "mama", 0, {"at": "30%", "dur": 2.2, "text": "!"}), ("pose", "red", "idle"))
    s.say("red", "I will, Mama! I will be very careful!", ("pose", "red", "cheer"), ("hop", "red", {"at": "40%"}), ("pose", "mama", "idle"))
    s.nar("So Little Red took her basket, and off she went, down the path.", ("pose", "mama", "wave", {"at": "30%"}), ("pose", "red", "idle"),
          ("walk", "red", 1500, 636, {"at": 0.4, "speed": 135}))

    # ---------------------------------------------------------------- 2 into the forest
    s = t.scene("Into the forest", "forest", mood="calm", title="Into the forest")
    s.prop("tree", "bigtree", 1120, 640, 1.0)
    s.actor("red", "girl", -150, 640, 1.0, hold="basket", **RED_C).actor("wolf", "wolf", 1030, 636, 0.9, face=-1, show=False, zy=600, **WOLF)
    s.nar("The forest was green and quiet. Little Red walked, and walked, and walked.", ("walk", "red", 470, 640, {"fit": True, "pose": "walk"}), ("fx", "leaves", 0, 0, {"dur": 60.0}))
    s.say("red", "La la la! What a lovely day for a walk!", ("pose", "red", "happy"), ("fx", "notes", "red", 0, {"dur": 3.5}))
    s.nar("But somebody was watching her, from behind a big tree.", ("pose", "red", "idle"), ("walk", "red", 640, 640, {"at": 0.3, "speed": 70}),
          ("show", "wolf", {"at": "35%"}), ("pose", "wolf", "sly", {"at": "35%"}), ("fx", "mark", "wolf", 0, {"at": "50%", "dur": 2.0, "text": "!"}), tail=0.7)

    # ---------------------------------------------------------------- 3 the wolf
    s = t.scene("The big gray wolf", "forest", mood="sneaky", title="The big gray wolf")
    s.actor("red", "girl", 400, 640, 1.05, face=1, hold="basket", **RED_C).actor("wolf", "wolf", -250, 626, 0.92, face=1, **WOLF)
    s.nar("Just then, a big gray wolf stepped out onto the path.", ("walk", "wolf", 820, 626, {"speed": 140}), ("pose", "red", "surprised", {"at": "60%"}), ("pose", "wolf", "sly", {"at": "70%"}))
    s.say("wolf", "Good morning, little girl. Where are you going, so early?", ("pose", "wolf", "sly"), ("pose", "red", "idle"))
    s.say("red", "Good morning, Mr. Wolf. I am going to my grandma's house.", ("pose", "red", "happy"), ("pose", "wolf", "idle"))
    s.say("red", "She is not feeling well, so I am bringing her some cake.", ("pose", "red", "happy"))
    s.say("wolf", "How nice! And where does your grandma live?", ("pose", "wolf", "sly"), ("cam", 760, 400, 1.1, {"dur": 2.5}))
    s.say("red", "In the little house, at the end of this path.", ("pose", "red", "idle"), ("pose", "wolf", "idle"))
    s.say("wolf", "I see... Why do you not pick some pretty flowers for her? She would love them!", ("pose", "wolf", "sly"), ("fx", "mark", "wolf", 0, {"at": "20%", "dur": 2.0, "text": "!"}))
    s.nar("And the wolf had a sneaky plan. He ran off through the trees, as fast as he could.", ("cam", 640, 360, 1.0, {"dur": 1.5}), ("pose", "wolf", "sly"),
          ("walk", "wolf", 1560, 626, {"at": 0.9, "speed": 460}), ("fx", "dust", "wolf", 0, {"at": 0.9, "dur": 1.0}), ("fx", "speed", "wolf", 0, {"at": 1.0, "dur": 2.0, "dir": 1}))
    s.say("red", "That is a good idea! Grandma loves flowers.", ("pose", "red", "cheer"), ("hop", "red", {"at": "40%"}), tail=0.5)

    # ---------------------------------------------------------------- 4 picking flowers
    s = t.scene("Picking flowers", "meadow_open", mood="happy", title="Picking flowers")
    s.prop("bsk", "basket", 360, 676, 1.0, show=False)
    s.actor("red", "girl", -150, 650, 1.05, hold="basket", **RED_C)
    s.nar("So Little Red left the path, and she found a meadow, full of flowers.", ("walk", "red", 520, 650, {"fit": True, "pose": "walk"}))
    s.say("red", "Red flowers, yellow flowers, and blue flowers! Grandma will love them!", ("hold", "red", "flowers", {"at": "10%"}), ("show", "bsk", {"at": "10%"}), ("pose", "red", "happy"), ("fx", "sparkle", "red", 0, {"dur": 3.5, "r": 110}))
    s.nar("She picked, and she picked, and she picked. She forgot all about the time.", ("walk", "red", 700, 660, {"at": 0.3, "speed": 60}), ("hop", "red", {"at": "40%"}), ("hop", "red", {"at": "75%"}), ("fx", "notes", "red", 0, {"dur": 4.0}))
    s.nar("At last, she picked up her basket, and she hurried to Grandma's house.", ("hold", "red", "basket", {"at": 0.2}), ("hide", "bsk", {"at": 0.2}), ("walk", "red", 1500, 650, {"at": 0.5, "speed": 190}), tail=0.6)

    # ---------------------------------------------------------------- 5 grandma's house: the wolf knocks
    s = t.scene("Grandma's little house", "meadow", mood="sneaky", title="Grandma's little house")
    s.prop("home", "cottage", 900, 566, 1.05, **GRANNY_HOUSE)
    s.actor("granny", "girl", 900, 604, 1.0, face=-1, show=False, **GRAN).actor("wolf", "wolf", -250, 620, 0.92, face=1, **WOLF)
    s.nar("Meanwhile, the wolf ran all the way to Grandma's little house.", ("walk", "wolf", 770, 620, {"speed": 400}), ("fx", "dust", "wolf", 0, {"at": 0.2, "dur": 1.0}), ("pose", "wolf", "sly", {"at": "80%"}))
    s.nar("Knock, knock, knock!", ("sfx", "knock", {"at": 0.15}), ("pose", "wolf", "knock"))
    s.say("granny", "Who is it?", ("pose", "wolf", "idle"))
    s.say("wolf", "It is me, Little Red Riding Hood! Please open the door!", ("pose", "wolf", "sly"), voice="wolfg")
    s.say("granny", "Oh my! That does not sound like my Little Red!", ("pose", "wolf", "sly"))
    s.nar("The wolf pushed the door open, and Grandma hid in the big wardrobe, quick as a flash!", ("set", "home", "door", 1.0, {"at": "20%", "dur": 1.0}), ("walk", "wolf", 890, 604, {"at": 1.2, "speed": 160}),
          ("hide", "wolf", {"at": 2.6}), ("fx", "mark", 900, 330, {"at": 0.6, "dur": 2.0, "text": "!"}), tail=0.6)

    # ---------------------------------------------------------------- 6 the wolf in grandma's bed
    s = t.scene("The wolf in Grandma's bed", "room", mood="sneaky", title="The wolf in Grandma's bed")
    s.prop("bed", "bed", 360, 650, 1.0, size="big").prop("wd", "wardrobe", 980, 640, 1.0, door=0.0)
    s.actor("wolf", "wolf", 1180, 640, 0.92, face=-1, **WOLF).actor("wolfb", "wolf", 290, 626, 0.86, face=1, show=False, zy=640, **NIGHTCAP)
    s.nar("Inside, the wolf found Grandma's nightcap, and her glasses.", ("walk", "wolf", 700, 640, {"at": 0.2, "speed": 150}), ("pose", "wolf", "sly", {"at": "60%"}))
    s.nar("He put them on, and he jumped into Grandma's bed. Hee, hee, hee!", ("walk", "wolf", 400, 640, {"at": 0.2, "speed": 220}), ("hide", "wolf", {"at": 1.4}), ("show", "wolfb", {"at": 1.4}),
          ("fx", "sparkle", 300, 500, {"at": 1.4, "dur": 2.5, "r": 120}), ("pose", "wolfb", "laugh", {"at": 1.8}), tail=0.6)
    s.nar("And he pulled the blanket up, and he waited for Little Red.", ("pose", "wolfb", "sly"), ("cam", 420, 470, 1.12, {"dur": 3.0}), tail=0.7)

    # ---------------------------------------------------------------- 7 little red arrives
    s = t.scene("At Grandma's door", "meadow", mood="calm", title="At Grandma's door")
    s.prop("home", "cottage", 900, 566, 1.05, **GRANNY_HOUSE)
    s.actor("red", "girl", -150, 628, 1.05, hold="basket", **RED_C)
    s.nar("At last, Little Red came to Grandma's house, with her basket full of cake and flowers.", ("walk", "red", 800, 628, {"fit": True, "pose": "walk"}))
    s.say("red", "That is strange. The door is open.", ("pose", "red", "think"), ("set", "home", "door", 1.0, {"at": 0.1, "dur": 1.0}))
    s.say("red", "Grandma? It is me, Little Red!", ("pose", "red", "idle"))
    s.nar("And she went inside.", ("walk", "red", 905, 606, {"dur": 1.0}), ("hide", "red", {"at": 1.05}), ("set", "home", "door", 0.0, {"at": 1.4, "dur": 0.6}))

    # ---------------------------------------------------------------- 8 what big ears, eyes, teeth
    s = t.scene("What big eyes you have", "room", mood="tense", title="What big eyes you have!")
    s.prop("bed", "bed", 360, 650, 1.0, size="big").prop("wd", "wardrobe", 980, 640, 1.0, door=0.0)
    s.actor("wolfb", "wolf", 290, 626, 0.86, face=1, zy=640, **NIGHTCAP).actor("wolf", "wolf", 300, 640, 0.92, face=1, show=False, **WOLF)
    s.actor("red", "girl", 1150, 650, 1.1, face=-1, hold="basket", **RED_C)
    s.nar("Little Red walked up to the bed. Grandma looked very strange!", ("walk", "red", 700, 650, {"fit": True, "pose": "walk"}), ("pose", "wolfb", "sly", {"at": "50%"}))
    s.say("red", "Grandma, what big ears you have!", ("pose", "red", "surprised"))
    s.say("wolfb", "All the better to hear you with, my dear!", ("pose", "wolfb", "sly"), ("pose", "red", "idle"), voice="wolfg")
    s.say("red", "Grandma, what big eyes you have!", ("pose", "red", "surprised"), ("walk", "red", 640, 650, {"speed": 60}))
    s.say("wolfb", "All the better to see you with, my dear!", ("pose", "wolfb", "sly"), ("pose", "red", "idle"), voice="wolfg", )
    s.say("red", "Grandma, what big teeth you have!", ("pose", "red", "scared"), ("fx", "mark", "red", 0, {"dur": 2.2, "text": "!"}), ("cam", 520, 470, 1.15, {"dur": 2.0}))
    s.say("wolfb", "All the better to...", ("pose", "wolfb", "sly"), ("pose", "red", "scared"), voice="wolfg")
    s.say("wolf", "GOBBLE you up!", ("hide", "wolfb", {"at": 0.0}), ("show", "wolf", {"at": 0.0}), ("pose", "wolf", "laugh", {"at": 0.0}), ("hop", "wolf", {"at": 0.05}),
          ("fx", "burst", 370, 205, {"at": 0.0, "dur": 2.0, "text": "GRRR!"}), ("cam", 640, 360, 1.0, {"at": 0.0, "dur": 1.2}), voice="wolf")
    s.nar("Little Red screamed, and she ran out of the house, as fast as she could!", ("pose", "red", "scared"), ("walk", "red", -300, 650, {"at": 0.2, "speed": 520}),
          ("pose", "wolf", "laugh", {"at": 0.2}), ("walk", "wolf", -400, 640, {"at": 1.0, "speed": 360}), tail=0.5)

    # ---------------------------------------------------------------- 9 the woodcutter
    s = t.scene("The kind woodcutter", "meadow", mood="chase", title="The kind woodcutter")
    s.prop("home", "cottage", 300, 566, 0.95, **GRANNY_HOUSE)
    s.actor("wood", "bear", 1120, 628, 1.0, face=-1, **WOODC)
    s.actor("red", "girl", 330, 612, 1.05, face=1, show=False, hold="basket", **RED_C).actor("wolf", "wolf", 300, 612, 0.92, face=1, show=False, **WOLF)
    s.nar("Little Red ran out of the house, and the big gray wolf ran after her!", ("show", "red", {"at": 0.1}), ("walk", "red", 780, 628, {"at": 0.2, "speed": 360}),
          ("show", "wolf", {"at": 0.9}), ("walk", "wolf", 560, 626, {"at": 1.0, "speed": 300}), ("pose", "wolf", "sly", {"at": 2.0}))
    s.say("red", "Help! Help! A wolf!", ("pose", "red", "scared"), ("hop", "red"), ("fx", "sweat", "red", 0, {"dur": 2.5}))
    s.nar("A kind woodcutter was working nearby, and he heard her cry.", ("pose", "wood", "surprised"), ("walk", "wood", 940, 628, {"at": 0.4, "speed": 150}), ("fx", "mark", "wood", 0, {"at": 0.3, "dur": 2.0, "text": "!"}))
    s.say("wood", "Stop right there, you big gray wolf!", ("pose", "wood", "proud"), ("pose", "wolf", "scared"), ("fx", "burst", 900, 300, {"dur": 1.8, "text": "STOP!", "color": "#3DB54A"}))
    s.say("wood", "Leave Little Red alone! Go away, and never come back!", ("pose", "wood", "proud"), ("cam", 760, 400, 1.1, {"dur": 2.0}))
    s.nar("The wolf was so scared, he ran away over the hills. And he never came back again!", ("cam", 640, 360, 1.0, {"dur": 1.5}), ("pose", "wolf", "scared"), ("face", "wolf", -1, {"at": 0.2}),
          ("walk", "wolf", -400, 626, {"at": 0.3, "speed": 560}), ("fx", "speed", "wolf", 0, {"at": 0.4, "dur": 2.2, "dir": -1}), ("pose", "red", "cheer", {"at": 1.0}), ("pose", "wood", "happy", {"at": 1.0}), tail=0.6)

    # ---------------------------------------------------------------- 10 grandma is safe
    s = t.scene("Grandma is safe", "room", mood="happy", title="Grandma is safe")
    s.prop("bed", "bed", 360, 650, 1.0, size="big").prop("wd", "wardrobe", 980, 640, 1.0, door=0.0)
    s.actor("granny", "girl", 980, 628, 1.0, face=-1, show=False, zy=700, **GRAN)                      # zy: drawn in front of the wardrobe she steps out of
    s.actor("red", "girl", -150, 650, 1.05, face=1, hold="basket", **RED_C).actor("wood", "bear", -330, 646, 1.0, face=1, zy=700, **WOODC)
    s.nar("Little Red and the woodcutter went back inside. But where was Grandma?", ("walk", "red", 740, 650, {"fit": True, "pose": "walk"}), ("walk", "wood", 600, 646, {"fit": True, "pose": "walk"}), ("pose", "red", "sad", {"at": "80%"}))
    s.say("red", "Grandma? Grandma, where are you?", ("pose", "red", "sad"), ("pose", "wood", "think"))
    s.nar("Then they heard a little noise, from the wardrobe. Knock, knock, knock!", ("sfx", "knock", {"at": "70%"}), ("fx", "mark", 980, 300, {"at": "70%", "dur": 2.0, "text": "?"}),
          ("pose", "red", "surprised", {"at": "70%"}), ("pose", "wood", "surprised", {"at": "70%"}))
    s.nar("Little Red opened the big wardrobe, and there was Grandma, safe and sound!", ("walk", "red", 790, 650, {"at": 0.8, "speed": 100}), ("set", "wd", "door", 1.0, {"at": 1.8, "dur": 1.0}),
          ("show", "granny", {"at": 2.8}), ("pose", "granny", "happy", {"at": 2.8}), ("fx", "sparkle", 980, 400, {"at": 2.8, "dur": 3.0, "r": 150}), ("pose", "wood", "happy", {"at": 2.8}))
    s.say("granny", "Oh, my dear Little Red! I was so scared!", ("walk", "granny", 940, 640, {"speed": 90}), ("pose", "granny", "scared"), ("pose", "red", "happy"),
          ("walk", "red", 850, 650, {"speed": 60}), ("walk", "wood", 700, 646, {"speed": 100}))
    s.say("red", "Grandma! I am so glad that you are safe!", ("pose", "red", "cheer"), ("hop", "red", {"at": "40%"}), ("pose", "granny", "happy"), ("pose", "wood", "happy"),
          ("fx", "hearts", "red", 0, {"at": "40%", "dur": 4.0}))

    # ---------------------------------------------------------------- 11 happy ending
    s = t.scene("Happily ever after", "meadow_dusk", mood="triumph", title="Happily ever after")
    s.prop("home", "cottage", 300, 566, 0.95, **GRANNY_HOUSE).prop("cake", "pie", 700, 700, 1.3)
    s.actor("red", "girl", 560, 640, 1.05, face=1, **RED_C).actor("granny", "girl", 860, 640, 1.0, face=-1, **GRAN).actor("wood", "bear", 1080, 636, 1.0, face=-1, **WOODC)
    s.nar("Then they all sat down together, and they ate the cake, and the honey. Yum, yum, yum!", ("pose", "red", "eat"), ("pose", "granny", "eat"), ("pose", "wood", "eat"), ("fx", "confetti", 0, 0, {"dur": 20.0}))
    s.say("red", "I am sorry that I talked to a stranger, and that I left the path.", ("pose", "red", "sad"), ("pose", "granny", "idle"), ("pose", "wood", "idle"))
    s.say("granny", "That is all right, my dear. Now you know what to do.", ("pose", "granny", "happy"), ("pose", "red", "idle"), ("fx", "hearts", "granny", 0, {"dur": 3.5}))
    s.say("wood", "And remember, if a stranger talks to you, tell a grown-up right away!", ("pose", "wood", "proud"), ("pose", "granny", "idle"))
    s.say("red", "I will, I promise!", ("pose", "red", "cheer"), ("hop", "red", {"at": "40%"}), ("pose", "wood", "happy"), ("pose", "granny", "happy"))
    s.nar("And Little Red Riding Hood never forgot. And they all lived happily ever after.", ("pose", "red", "happy"), ("fx", "sparkle", 700, 460, {"dur": 4.0, "r": 330}), tail=0.8)

    _outro(t, "Remember, little ones: stay on the path, and never talk to strangers.", caption="Stay on the path, and stay safe!")
    return t


# ================================================================================================ the gingerbread man
OLD_W = dict(dress="#7BC67B", hair="#E4E4EC", granny="#FFD27A")
OLD_M = dict(gramps="#8C6BC8", hair="#E4E4EC")
FARM_PIG = dict(outfit="#F2B632", hat_kind="straw")
BERRY_BEAR = dict(fur="#7A4A25", extra="bib", outfit="#3E8EDE", hold="basket")
FOX = dict(fur="#E8893A")
GM_COTTAGE = dict(wall="#FFF1D0", roof="#5FA8D3")
REFRAIN = "Run, run, as fast as you can! You cannot catch me, I am the Gingerbread Man!"


def gingerbread_man(lang="en"):
    t = Tale("tale-gingerbread-man", "The Gingerbread Man | Fairy Tale Story for Kids | Bibi Buzz TV",
             "Run, run, as fast as you can! Watch the classic fairy tale of The Gingerbread Man: a little cookie jumps out of the oven and runs away from an old woman, "
             "an old man, a pig and a bear, until he meets a sly fox at the river. A gentle, colorful animated story in simple English for toddlers and preschoolers.",
             TAGS + ["gingerbread man", "the gingerbread man", "run run as fast as you can", "gingerbread man story"],
             {"nar": NAR, "gm": ("en-US-EricNeural", "+2%", "+20Hz"), "woman": (ARIA, "-12%", "-10Hz"), "man": ("en-US-ChristopherNeural", "-10%", "-14Hz"),
              "pig": (ARIA, "+2%", "+18Hz"), "bear": (GUY, "-14%", "-22Hz"), "fox": (GUY, "-4%", "+12Hz")}, lang=lang)
    t.bubble_tint = {"gm": "#FFE9C8", "woman": "#E4F6E4", "man": "#EADBC8", "pig": "#FFE3EE", "bear": "#EADBC8", "fox": "#FFE4CC"}
    t.cover = dict(bg="meadow", title=("THE GINGERBREAD", "MAN"), size=104, gap=108,
                   actors=[("old", "girl", 170, 704, 1.3, 1, "surprised", OLD_W), ("gm", "ginger", 520, 712, 1.65, 1, "cheer", {}),
                           ("fox", "wolf", 1010, 712, 1.32, -1, "sly", FOX)])
    _intro(t, ("THE GINGERBREAD", "MAN"), "Today's story is... The Gingerbread Man!")

    # ---------------------------------------------------------------- 1 the old woman and the old man
    s = t.scene("A little cottage", "meadow", mood="happy", title="The old woman and the old man")
    s.prop("home", "cottage", 300, 566, 0.95, **GM_COTTAGE)
    s.actor("woman", "girl", 700, 622, 1.1, face=1, **OLD_W).actor("man", "girl", 900, 632, 1.12, face=-1, **OLD_M)
    s.nar("Once upon a time, a kind old woman and a kind old man lived in a little cottage.", ("pose", "woman", "happy"), ("pose", "man", "happy"))
    s.say("woman", "Oh, how I wish we had a little child to play with!", ("pose", "woman", "sad"), ("pose", "man", "idle"))
    s.say("man", "I have an idea! Let us bake a gingerbread man!", ("pose", "man", "cheer"), ("hop", "man", {"at": "40%"}), ("pose", "woman", "surprised"))
    s.say("woman", "What a wonderful idea! Let us go to the kitchen!", ("pose", "woman", "cheer"), ("hop", "woman", {"at": "40%"}), ("pose", "man", "happy"))
    s.nar("So the old woman and the old man went into the cottage, to bake.", ("pose", "woman", "idle"), ("pose", "man", "idle"), ("set", "home", "door", 1.0, {"at": 0.2, "dur": 0.9}),
          ("walk", "woman", 305, 606, {"at": 0.4, "speed": 190}), ("hide", "woman", {"at": 2.7}), ("walk", "man", 305, 612, {"at": 0.9, "speed": 190}), ("hide", "man", {"at": 4.2}),
          ("set", "home", "door", 0.0, {"at": 4.4, "dur": 0.6}), tail=0.5)

    # ---------------------------------------------------------------- 2 baking
    s = t.scene("The kitchen", "room", mood="happy", title="Baking a gingerbread man")
    s.prop("oven", "oven", 290, 650, 1.35, door=0.0).prop("cnt", "counter", 960, 650, 1.0)
    s.actor("woman", "girl", -150, 664, 1.1, face=1, **OLD_W).actor("man", "girl", -330, 668, 1.12, face=1, **OLD_M)
    s.actor("dough", "ginger", 945, 504, 0.42, face=-1, show=False, flat=True, zy=900)
    s.actor("gm", "ginger", 290, 624, 0.55, face=1, show=False, flat=True, zy=900)
    s.nar("In the kitchen, the old woman mixed the flour, and the sugar, and the ginger.",
          ("walk", "woman", 770, 664, {"fit": True, "pose": "walk"}), ("walk", "man", 560, 668, {"fit": True, "pose": "walk"}), ("fx", "dust", 880, 500, {"at": 3.4, "dur": 1.0, "size": 1.2}))
    s.nar("Then she rolled out the dough, and she cut out a little man. She gave him two eyes, a big smile, and three sweet buttons.",
          ("show", "dough", {"at": "35%"}), ("pose", "dough", "sleep", {"at": "35%"}), ("fx", "sparkle", 945, 440, {"at": "35%", "dur": 3.0, "r": 90}), ("pose", "woman", "happy", {"at": "40%"}), ("pose", "man", "think", {"at": "40%"}))
    s.say("woman", "There you go, my little gingerbread man!", ("pose", "woman", "happy"), ("pose", "man", "happy"))
    s.nar("Into the oven he went! The old woman closed the door, and they waited.",
          ("hide", "dough", {"at": 0.3}), ("set", "oven", "door", 1.0, {"at": 0.3, "dur": 0.7}), ("show", "gm", {"at": 1.1}), ("pose", "gm", "sleep", {"at": 1.1}),
          ("set", "oven", "door", 0.0, {"at": 3.0, "dur": 0.6}), ("hide", "gm", {"at": 3.0}), ("pose", "woman", "idle"), ("pose", "man", "idle"), tail=0.4)
    s.nar("Soon, the whole kitchen smelled so good. Mmm! Yum!", ("fx", "steam", 340, 440, {"dur": 6.0}), ("pose", "woman", "eat", {"at": "40%"}), ("pose", "man", "eat", {"at": "40%"}))
    s.nar("Ding! The oven was ready. The old man opened the oven door, and... pop!",
          ("sfx", "ding", {"at": 0.2}), ("set", "oven", "door", 1.0, {"at": 2.6, "dur": 0.4}), ("show", "gm", {"at": 3.2}), ("pose", "gm", "cheer", {"at": 3.2}),
          ("fx", "burst", 300, 330, {"at": 3.2, "dur": 1.6, "text": "POP!"}), ("pose", "woman", "surprised", {"at": 3.2}), ("pose", "man", "surprised", {"at": 3.2}))
    s.say("gm", REFRAIN, ("scale", "gm", 1.4, {"at": 0.0, "dur": 0.5}), ("hop", "gm", {"at": 0.05}), ("walk", "gm", 440, 690, {"at": 0.05, "dur": 0.5}), ("pose", "gm", "laugh", {"at": 0.6}),
          ("hop", "gm", {"at": "50%"}), ("pose", "woman", "surprised"), ("pose", "man", "surprised"))
    s.say("woman", "Oh my! Stop, little gingerbread man!", ("walk", "gm", 1500, 690, {"at": 0.15, "speed": 430}), ("pose", "woman", "wave"), ("pose", "man", "wave"), tail=0.4)

    # ---------------------------------------------------------------- 3 the chase begins
    s = t.scene("The chase begins", "meadow", mood="chase", title="Run, run, as fast as you can!")
    s.prop("home", "cottage", 260, 566, 0.95, **GM_COTTAGE)
    s.actor("gm", "ginger", 262, 612, 0.75, face=1, show=False, zy=900)
    s.actor("woman", "girl", 262, 606, 1.1, face=1, show=False, **OLD_W).actor("man", "girl", 262, 612, 1.12, face=1, show=False, **OLD_M)
    s.nar("Out of the cottage door he ran, and down the road! The old woman and the old man ran after him.",
          ("set", "home", "door", 1.0, {"at": 0.1, "dur": 0.6}), ("show", "gm", {"at": 0.5}), ("walk", "gm", 900, 650, {"at": 0.6, "speed": 360}),
          ("show", "woman", {"at": 1.3}), ("walk", "woman", 560, 640, {"at": 1.4, "speed": 300}), ("show", "man", {"at": 1.9}), ("walk", "man", 430, 644, {"at": 2.0, "speed": 280}),
          ("set", "home", "door", 0.0, {"at": 3.0, "dur": 0.6}), ("fx", "dust", 300, 620, {"at": 0.7, "dur": 1.0}))
    s.say("woman", "Stop, stop! Come back, little one!", ("pose", "woman", "wave"), ("pose", "man", "idle"), ("pose", "gm", "idle"))
    s.say("man", "Come back! It is not safe to run away!", ("pose", "man", "wave"), ("pose", "woman", "idle"))
    s.say("gm", REFRAIN, ("face", "gm", -1), ("pose", "gm", "laugh"), ("hop", "gm", {"at": "50%"}), ("pose", "woman", "scared"), ("pose", "man", "scared"))
    s.nar("But the gingerbread man ran, and ran, and ran. The old woman and the old man could not catch him.",
          ("walk", "gm", 1500, 650, {"at": 0.1, "speed": 430}), ("pose", "woman", "tired", {"at": 0.6}), ("pose", "man", "tired", {"at": 0.6}),
          ("fx", "sweat", "woman", 0, {"at": 0.6, "dur": 4.0}), ("fx", "sweat", "man", 0, {"at": 0.6, "dur": 4.0}), tail=0.5)

    # ---------------------------------------------------------------- 4 the pig
    s = t.scene("The little pig", "meadow", mood="chase", title="The little pig")
    s.actor("pig", "pig", 860, 640, 1.0, face=-1, **FARM_PIG).actor("gm", "ginger", -200, 650, 0.75, face=1, zy=900)
    s.nar("The gingerbread man ran past a little farm. A little pig was playing in the yard.", ("pose", "pig", "happy"), ("hop", "pig", {"at": "60%"}))
    s.nar("Along came the gingerbread man, running as fast as the wind!", ("walk", "gm", 520, 650, {"speed": 400}), ("fx", "dust", "gm", 0, {"at": 1.0, "dur": 1.0}), ("pose", "pig", "surprised", {"at": "60%"}))
    s.say("gm", REFRAIN, ("face", "gm", 1), ("pose", "gm", "laugh"), ("hop", "gm", {"at": "50%"}), ("pose", "pig", "surprised"))
    s.say("pig", "Oh my! Stop, little cookie! The old woman is looking for you!", ("walk", "gm", 1500, 650, {"at": 0.1, "speed": 430}), ("pose", "pig", "wave"), ("walk", "pig", 1500, 644, {"at": "35%", "speed": 300}),
          ("fx", "mark", "pig", 0, {"dur": 2.0, "text": "!"}), tail=0.3)

    # ---------------------------------------------------------------- 5 the bear
    s = t.scene("The big bear", "forest", mood="chase", title="The big bear")
    s.actor("bear", "bear", 900, 640, 1.1, face=-1, **BERRY_BEAR).actor("gm", "ginger", -200, 650, 0.75, face=1, zy=900)
    s.nar("Deep in the forest, a big bear was picking berries.", ("pose", "bear", "happy"), ("fx", "leaves", 0, 0, {"dur": 60.0}))
    s.nar("Along came the gingerbread man, running past the trees.", ("walk", "gm", 520, 650, {"speed": 400}), ("fx", "dust", "gm", 0, {"at": 1.0, "dur": 1.0}), ("pose", "bear", "surprised", {"at": "60%"}))
    s.say("gm", REFRAIN, ("face", "gm", 1), ("pose", "gm", "laugh"), ("hop", "gm", {"at": "50%"}), ("pose", "bear", "surprised"))
    s.say("bear", "Stop, little cookie! It is not safe to run so far away!", ("walk", "gm", 1500, 650, {"at": 0.1, "speed": 430}), ("pose", "bear", "wave"), ("walk", "bear", 1500, 644, {"at": "35%", "speed": 280}),
          ("fx", "mark", "bear", 0, {"dur": 2.0, "text": "!"}), tail=0.3)

    # ---------------------------------------------------------------- 6 the river and the fox
    s = t.scene("The wide river", "river", mood="sneaky", title="The wide river")
    s.prop("wat", "water", 640, 700, 1.0)
    s.actor("gm", "ginger", -200, 650, 0.75, face=1, flat=True, zy=900)
    s.actor("fox", "wolf", 430, 650, 0.95, face=-1, show=False, **FOX)
    s.nar("The gingerbread man ran, and ran, until he came to a wide, blue river.", ("walk", "gm", 250, 650, {"speed": 330, "pose": "run"}), ("pose", "gm", "scared", {"at": 2.4}))
    s.say("gm", "Oh no! A river! I cannot swim. I will get all soggy!", ("pose", "gm", "scared"), ("fx", "sweat", "gm", 0, {"dur": 3.0}))
    s.nar("Just then, a sly fox stepped out from behind the reeds.", ("show", "fox", {"at": 0.9}), ("pose", "fox", "sly", {"at": 0.9}), ("fx", "mark", 430, 300, {"at": 1.0, "dur": 2.0, "text": "!"}), ("pose", "gm", "surprised", {"at": 1.0}))
    s.say("fox", "Hello, little gingerbread man. Why are you in such a hurry?", ("pose", "fox", "sly"), ("pose", "gm", "idle"))
    s.say("gm", "I ran away from an old woman, an old man, a pig, and a bear. And I can run away from you!", ("pose", "gm", "proud"), ("pose", "fox", "idle"))
    s.say("fox", "Oh, I do not want to chase you. I want to help you cross the river.", ("pose", "fox", "sly"), ("pose", "gm", "think"))
    s.say("fox", "Hop on my tail, and I will carry you across.", ("face", "fox", 1), ("pose", "fox", "sly"), ("fx", "sparkle", 430, 420, {"at": "50%", "dur": 2.5, "r": 100}))
    s.say("gm", "Hmm... All right! But please do not let me get wet!", ("pose", "gm", "happy"), ("walk", "gm", 348, 548, {"at": "55%", "dur": 0.6, "pose": "jump"}), ("hop", "gm", {"at": "55%"}), ("scale", "gm", 0.72, {"at": "55%", "dur": 0.5}), tail=0.4)

    # ---------------------------------------------------------------- 7 across the river
    s = t.scene("Across the river", "river", mood="sneaky", title="Across the river")
    s.prop("wat", "water", 640, 700, 1.0)
    s.actor("fox", "wolf", 430, 650, 0.95, face=1, **FOX)
    s.actor("gm", "ginger", 348, 548, 0.54, face=1, flat=True, zy=900)
    s.nar("So the gingerbread man sat on the fox's tail, and the fox began to swim.", ("walk", "fox", 510, 650, {"at": 0.3, "dur": 3.6}), ("walk", "gm", 428, 548, {"at": 0.3, "dur": 3.6, "pose": "idle"}),
          ("fx", "splash", 450, 640, {"at": 0.4, "dur": 1.0}), ("pose", "fox", "sly"), ("pose", "gm", "happy", {"at": 1.0}))
    s.say("fox", "The water is getting deeper! Hop on my head, so you do not get wet!", ("walk", "fox", 650, 650, {"at": 0.2, "dur": 4.0}), ("walk", "gm", 540, 392, {"at": 0.2, "dur": 2.0, "pose": "jump"}),
          ("walk", "gm", 650, 418, {"at": 2.2, "dur": 2.0, "pose": "jump"}), ("hop", "gm", {"at": 0.3}), ("hop", "gm", {"at": 2.3}), ("pose", "fox", "sly"))
    s.nar("Now the gingerbread man sat on top of the fox's head. The river was wide, and the other side was far away.", ("pose", "gm", "happy"), ("pose", "fox", "idle"), ("cam", 650, 470, 1.12, {"at": 1.0, "dur": 3.0}))
    s.say("fox", "Hmm. You are so small, and I am so hungry. And you smell so yummy!", ("pose", "fox", "laugh"), ("pose", "gm", "scared", {"at": "40%"}), ("fx", "mark", "gm", 0, {"at": "45%", "dur": 2.0, "text": "!"}), ("cam", 650, 440, 1.3, {"dur": 3.0}))
    s.say("gm", "Oh no! Help! Help!", ("pose", "gm", "scared"), ("hop", "gm", {"at": "20%"}), ("hop", "gm", {"at": "60%"}), ("fx", "sweat", "gm", 0, {"dur": 3.0}), tail=0.4)

    # ---------------------------------------------------------------- 8 just in time
    s = t.scene("Just in time", "river", mood="chase", title="Just in time")
    s.prop("wat", "water", 640, 700, 1.0)
    s.actor("fox", "wolf", 650, 650, 0.95, face=1, **FOX)
    s.actor("gm", "ginger", 650, 418, 0.54, face=1, flat=True, zy=900)
    s.actor("woman", "girl", -150, 650, 1.1, face=1, **OLD_W).actor("man", "girl", -300, 654, 1.12, face=1, **OLD_M)
    s.actor("pig", "pig", -450, 648, 1.0, face=1, **FARM_PIG).actor("bear", "bear", -600, 652, 1.1, face=1, **BERRY_BEAR)
    s.nar("Just then, the old woman, the old man, the pig, and the bear came running to the river!",
          ("pose", "fox", "sly"), ("pose", "gm", "scared"), ("walk", "woman", 380, 650, {"at": 0.3, "speed": 330}), ("walk", "man", 285, 654, {"at": 0.3, "speed": 330}),
          ("walk", "pig", 195, 648, {"at": 0.3, "speed": 330}), ("walk", "bear", 90, 652, {"at": 0.3, "speed": 330}), ("fx", "dust", 200, 660, {"at": 1.5, "dur": 1.0}))
    s.say("woman", "Stop, Mr. Fox! Please do not eat our gingerbread man!", ("pose", "woman", "scared"), ("pose", "man", "scared"), ("pose", "pig", "scared"), ("pose", "bear", "scared"),
          ("face", "fox", -1), ("pose", "fox", "surprised"), ("pose", "gm", "wave"))
    s.say("man", "Wait, Mr. Fox! You must be so hungry!", ("pose", "man", "think"), ("pose", "woman", "idle"), ("pose", "pig", "idle"), ("pose", "bear", "idle"))
    s.say("fox", "Oh... Yes, I am very, very hungry. I am sorry that I tried to trick him.", ("pose", "fox", "sad"), ("pose", "gm", "idle"), ("pose", "man", "idle"))
    s.say("woman", "Bring our gingerbread man back to us, and we will bake you a big apple pie!", ("pose", "woman", "happy"), ("pose", "fox", "idle"))
    s.say("fox", "Really? Oh, thank you! You are so kind!", ("pose", "fox", "happy"), ("fx", "hearts", "fox", 0, {"at": "30%", "dur": 3.0}), ("walk", "fox", 470, 650, {"at": "40%", "speed": 90}),
          ("walk", "gm", 470, 418, {"at": "40%", "speed": 90, "pose": "idle"}), ("pose", "gm", "happy"), ("pose", "woman", "happy"))
    s.nar("The fox carried the gingerbread man safely back across the river. And the gingerbread man hopped down, into the old woman's arms.",
          ("walk", "fox", 440, 650, {"at": 0.3, "dur": 1.2}), ("walk", "gm", 440, 418, {"at": 0.3, "dur": 1.2, "pose": "idle"}), ("walk", "gm", 392, 646, {"at": 2.2, "dur": 0.7, "pose": "jump"}), ("hop", "gm", {"at": 2.2}),
          ("scale", "gm", 1.39, {"at": 2.2, "dur": 0.6}), ("pose", "woman", "cheer", {"at": 3.0}), ("fx", "hearts", "woman", 0, {"at": 3.0, "dur": 4.0}), ("pose", "gm", "happy", {"at": 3.0}), tail=0.5)

    # ---------------------------------------------------------------- 9 pie for everyone
    s = t.scene("Pie for everyone", "meadow_dusk", mood="triumph", title="A pie for everyone")
    s.prop("home", "cottage", 230, 566, 0.9, **GM_COTTAGE).prop("pie", "pie", 740, 684, 1.6, show=False)
    s.actor("woman", "girl", 440, 636, 1.05, face=1, **OLD_W).actor("man", "girl", 330, 632, 1.05, face=1, **OLD_M).actor("gm", "ginger", 590, 654, 0.78, face=1)
    s.actor("fox", "wolf", 900, 640, 0.9, face=-1, **FOX).actor("pig", "pig", 1020, 648, 0.95, face=-1, **FARM_PIG).actor("bear", "bear", 1140, 636, 1.05, face=-1, **BERRY_BEAR)
    s.nar("Back at the cottage, the old woman baked a big, warm apple pie, for everyone.", ("show", "pie", {"at": 0.6}), ("fx", "sparkle", 740, 600, {"at": 0.6, "dur": 3.0, "r": 150}), ("fx", "steam", 740, 622, {"at": 1.0, "dur": 20.0}),
          ("pose", "gm", "happy"), ("pose", "woman", "happy"))
    s.say("gm", "I am sorry that I ran away. Home is the best place to be!", ("pose", "gm", "sad"), ("pose", "woman", "idle"))
    s.say("woman", "We love you, little one! We were so worried about you!", ("pose", "woman", "happy"), ("pose", "gm", "idle"), ("fx", "hearts", "woman", 0, {"dur": 3.5}))
    s.say("fox", "And I am sorry that I tried to trick you, little one.", ("pose", "fox", "sad"), ("pose", "woman", "idle"))
    s.say("gm", "That is all right, Mr. Fox. Let us share the pie!", ("pose", "gm", "cheer"), ("hop", "gm", {"at": "40%"}), ("pose", "fox", "happy"), ("fx", "confetti", 0, 0, {"dur": 30.0}))
    s.nar("And they all ate the yummy pie together. Yum, yum, yum!", ("pose", "gm", "eat"), ("pose", "woman", "eat"), ("pose", "man", "eat"), ("pose", "fox", "eat"), ("pose", "pig", "eat"), ("pose", "bear", "eat"))
    s.nar("And the gingerbread man never ran away again. And they all lived happily ever after.", ("pose", "gm", "happy"), ("pose", "woman", "happy"), ("pose", "man", "happy"), ("pose", "fox", "happy"),
          ("fx", "sparkle", 700, 460, {"dur": 4.0, "r": 330}), tail=0.8)

    _outro(t, "Remember, little ones: stay close to the people who love you.", caption="Stay close to the people who love you!")
    return t


# ================================================================================================ the three billy goats gruff
GOAT_S = dict(fur="#F7F1E3", scarf="#FF6B8B", horns=0.7)
GOAT_M = dict(fur="#E5C99C", scarf="#FFD23F", horns=1.0)
GOAT_B = dict(fur="#8F8179", scarf="#3E8EDE", horns=1.25, horn="#D9C98E")
TROLL = dict(hold="club")
K_S, K_M, K_B, K_T = 0.52, 0.72, 0.92, 0.80                  # (no depth scaling in the gorge scenes: everybody is "flat")
DECK, POOL, TROLL_X = 440, 688, 780                          # the goats' feet on the bridge, the troll's feet in the stream, where the troll lives
BIG_X, MID_X, LIT_X = 135, 245, 340                          # the three brothers on the dry hill (left bank)
RBIG_X, RMID_X, RLIT_X = 985, 1110, 1205                     # ... and on the green hill (right bank)
FIGHT_X, HIT_X, WIN_X = 460, 660, RBIG_X                     # where the big goat stops to talk to the troll, where his horns hit him, where he walks to afterwards
TROLL_UP = 800                                               # where the troll jumps up onto the bridge
TROLL_Q = "Who is that, tripping over my bridge?"
TROLL_EAT = "Grr! Now I am going to gobble you up!"


def _gorge(s):
    """The bridge over the gorge and the front of the stream (see-through: it hides the troll's feet)."""
    return s.prop("bridge", "bridge", 640, DECK, 1.0).prop("water", "gorge_water", 640, 700, 1.0)


def _steps(k, dist, dur, at=0.0, c0=0.0, gain=0.5, heavy=False):
    """The trip-trap of hooves: one sound for every step of a goat that walks `dist` px in `dur` s, starting at `at`, after it already
    walked `c0` px in this scene. It follows the gait of story._draw_actor (one step per 46 * k + 0.05 * speed px; the walk eases
    in and out a little), so every sound lands on a foot. heavy = a big goat: thuds."""
    stride = 46.0 * max(0.6, k) + 0.05 * dist / dur
    acts, n = [], int(c0 // stride) + 1
    while n * stride - c0 <= dist + 1e-6:
        want = (n * stride - c0) / dist
        lo, hi = 0.0, 1.0
        for _ in range(24):                                   # solve u * 0.86 + 0.14 * ease(u) = want
            u = (lo + hi) / 2
            if u * 0.86 + 0.14 * ease(u) < want:
                lo = u
            else:
                hi = u
        tt = at + dur * lo
        if heavy:
            acts.append(("sfx", "thud", {"at": tt, "gain": gain * 1.2}))
            acts.append(("sfx", ("hoof", "hoof2")[n % 2], {"at": tt, "gain": gain * 0.8}))
        else:
            acts.append(("sfx", ("hoof", "hoof2")[n % 2], {"at": tt, "gain": gain}))
        n += 1
    return acts


def _taps(n, at=0.0, gap=0.42, gain=0.45):
    """n hoof taps that are heard from far away (trip, trap ...)."""
    return [("sfx", ("hoof", "hoof2")[i % 2], {"at": at + i * gap, "gain": gain}) for i in range(n)]


def three_billy_goats(lang="en"):
    t = Tale("tale-three-billy-goats-gruff", "The Three Billy Goats Gruff | Fairy Tale Story for Kids | Bibi Buzz TV",
             "Trip, trap! Trip, trap! Watch the classic fairy tale of The Three Billy Goats Gruff: three hungry brothers want to cross the old wooden bridge, to eat the sweet green "
             "grass on the other side, but a big, grumpy troll lives under it. A gentle, colorful animated story in simple English for toddlers and preschoolers.",
             TAGS + ["three billy goats gruff", "billy goats gruff", "the three billy goats gruff", "troll under the bridge", "trip trap trip trap"],
             {"nar": NAR, "lit": (ANA, "+4%", "+24Hz"), "mid": ("en-US-EricNeural", "+0%", "+8Hz"), "big": (GUY, "-12%", "-14Hz"),
              "troll": ("en-US-ChristopherNeural", "-16%", "-26Hz")}, lang=lang)
    t.bubble_tint = {"lit": "#FFE3EE", "mid": "#FFF3C4", "big": "#DCEBFF", "troll": "#DDEFC8"}
    t.cover = dict(bg="meadow", title=("THE THREE BILLY", "GOATS GRUFF"), size=104, gap=108,
                   actors=[("lit", "goat", 140, 706, 1.12, 1, "happy", GOAT_S), ("mid", "goat", 375, 708, 1.3, 1, "cheer", GOAT_M),
                           ("big", "goat", 650, 712, 1.42, 1, "proud", GOAT_B), ("troll", "troll", 1070, 712, 1.4, -1, "sly", TROLL)])
    _intro(t, ("THE THREE BILLY", "GOATS GRUFF"), "Today's story is... The Three Billy Goats Gruff!")

    # ---------------------------------------------------------------- 1 three hungry goats
    s = t.scene("Three hungry goats", "meadow_gorge", mood="happy", title="Three hungry billy goats")
    _gorge(s)
    s.actor("big", "goat", -330, DECK, K_B, face=1, flat=True, **GOAT_B).actor("mid", "goat", -215, DECK, K_M, face=1, flat=True, **GOAT_M)
    s.actor("lit", "goat", -105, DECK, K_S, face=1, flat=True, **GOAT_S).actor("troll", "troll", TROLL_X, POOL, K_T, face=-1, show=False, flat=True, **TROLL)
    s.nar("Once upon a time, three billy goats lived on a dry, brown hill.",
          ("walk", "lit", LIT_X, DECK, {"fit": True}), ("walk", "mid", MID_X, DECK, {"fit": True}), ("walk", "big", BIG_X, DECK, {"fit": True}))
    s.nar("There was a little goat, a middle goat, and a big goat.", ("pose", "lit", "happy"), ("pose", "mid", "happy"), ("pose", "big", "happy"),
          ("hop", "lit", {"at": "@little|küçük"}), ("hop", "mid", {"at": "@middle|ortanca"}), ("hop", "big", {"at": "@big goat|büyük"}))
    s.nar("They were brothers, and they loved to eat green grass.", ("pose", "lit", "eat"), ("pose", "mid", "eat"), ("pose", "big", "eat"),
          ("sfx", "munch", {"at": "55%"}), ("sfx", "munch", {"at": "85%"}))
    s.say("lit", "Oh no! All the grass on our hill is gone!", ("pose", "lit", "sad"), ("pose", "mid", "sad"), ("pose", "big", "idle"))
    s.say("mid", "My tummy is rumbling. I am so hungry!", ("pose", "mid", "sad"), ("pose", "lit", "idle"))
    s.say("big", "Do not worry, brothers. Look across the bridge!", ("pose", "big", "wave"), ("pose", "mid", "idle"))
    s.nar("On the other side of the bridge, there was a hill full of sweet, green grass.",
          ("pose", "big", "idle"), ("pose", "lit", "surprised"), ("pose", "mid", "surprised"), ("fx", "sparkle", 1110, 330, {"at": 0.3, "dur": 4.5, "r": 190}))
    s.say("lit", "Yum! Let us go and eat it!", ("pose", "lit", "cheer"), ("hop", "lit", {"at": "35%"}), ("pose", "mid", "cheer"), ("pose", "big", "happy"))
    s.nar("But under the bridge, there lived a big, grumpy troll. He did not like anyone to cross his bridge!",
          ("show", "troll", {"at": "42%"}), ("pose", "troll", "sly", {"at": "42%"}), ("pose", "lit", "scared", {"at": "46%"}), ("pose", "mid", "scared", {"at": "46%"}),
          ("pose", "big", "surprised", {"at": "46%"}), ("fx", "mark", "lit", 0, {"at": "46%", "dur": 1.8, "text": "!"}),
          ("pose", "troll", "knock", {"at": "78%"}), ("sfx", "thud", {"at": "78%", "gain": 0.9}))
    s.say("big", "Do not be afraid. I have a plan!", ("pose", "big", "proud"), ("pose", "lit", "idle"), ("pose", "mid", "idle"), ("pose", "troll", "sly"))
    s.say("big", "Little brother, you go first.", ("pose", "big", "wave"), ("pose", "lit", "surprised"))
    s.say("big", "Then middle brother. Then me!", ("pose", "big", "idle"), ("pose", "lit", "idle"), ("pose", "mid", "happy"))
    s.say("lit", "Okay! Here I go!", ("pose", "lit", "cheer"), ("hop", "lit", {"at": "40%"}), ("pose", "mid", "happy"), ("pose", "big", "happy"), tail=0.5)

    # ---------------------------------------------------------------- 2 the grumpy troll
    s = t.scene("The grumpy troll", "meadow_gorge", mood="sneaky", title="The grumpy troll")
    _gorge(s)
    s.actor("troll", "troll", TROLL_X, POOL, K_T, face=-1, flat=True, **TROLL)
    s.nar("Under the bridge, the grumpy troll was waiting. His tummy was rumbling, too!", ("cam", 780, 520, 1.4, {"at": 0.0, "dur": 2.6}), ("pose", "troll", "sly"))
    s.say("troll", "Grr... I am so hungry! I hope something yummy comes along!", ("pose", "troll", "think"))
    s.nar("Just then, he heard a sound. Trip, trap! Trip, trap!", ("pose", "troll", "surprised", {"at": "20%"}), ("fx", "mark", "troll", 0, {"at": "20%", "dur": 1.8, "text": "!"}),
          *_taps(5, at=1.6), ("pose", "troll", "sly", {"at": -1.0}), ("hide", "troll", {"at": -0.45}), tail=0.3)

    # ---------------------------------------------------------------- 3 little billy goat gruff
    s = t.scene("Little Billy Goat Gruff", "meadow_gorge", mood="sneaky", title="Little Billy Goat Gruff")
    _gorge(s)
    s.actor("big", "goat", BIG_X, DECK, K_B, face=1, flat=True, **GOAT_B).actor("mid", "goat", MID_X, DECK, K_M, face=1, flat=True, **GOAT_M)
    s.actor("lit", "goat", LIT_X, DECK, K_S, face=1, flat=True, **GOAT_S).actor("troll", "troll", TROLL_X, POOL, K_T, face=-1, show=False, flat=True, **TROLL)
    s.nar("Little Billy Goat Gruff walked onto the bridge. Trip, trap! Trip, trap!", ("walk", "lit", 560, DECK, {"at": 0.3, "dur": 3.9}),
          *_steps(K_S, 560 - LIT_X, 3.9, at=0.3), ("pose", "mid", "scared"), ("pose", "big", "idle"))
    s.say("troll", TROLL_Q, ("show", "troll"), ("pose", "troll", "sly"), ("pose", "lit", "scared"), ("fx", "mark", "lit", 0, {"at": 0.3, "dur": 1.8, "text": "!"}))
    s.say("lit", "It is only me, Little Billy Goat Gruff.", ("pose", "lit", "shrug"), ("pose", "troll", "idle"))
    s.say("lit", "I am going to the green hill, to eat some grass.", ("pose", "lit", "happy"))
    s.say("troll", TROLL_EAT, ("pose", "troll", "knock"), ("sfx", "thud", {"at": 0.25, "gain": 0.9}), ("pose", "lit", "scared"), ("fx", "sweat", "lit", 0, {"at": "30%", "dur": 3.0}))
    s.say("lit", "Please do not eat me! I am only a little goat.", ("pose", "lit", "scared"), ("pose", "troll", "idle"))
    s.say("lit", "My brother is coming soon. He is much bigger!", ("pose", "lit", "wave"))
    s.say("troll", "Hmm... Bigger, you say? Off you go, then!", ("pose", "troll", "think"), ("pose", "lit", "idle"))
    s.nar("So Little Billy Goat Gruff skipped across the bridge, and up the green hill. Munch, munch, munch!", ("walk", "lit", RLIT_X, DECK, {"at": 0.3, "dur": 4.6}),
          *_steps(K_S, RLIT_X - 560, 4.6, at=0.3, c0=560 - LIT_X, gain=0.45), ("hide", "troll", {"at": 0.6}), ("pose", "mid", "happy"), ("pose", "big", "happy"),
          ("pose", "lit", "eat", {"at": -1.4}), ("sfx", "munch", {"at": -1.2}), ("sfx", "munch", {"at": -0.7}), ("sfx", "munch", {"at": -0.2}), tail=0.5)

    # ---------------------------------------------------------------- 4 middle billy goat gruff
    s = t.scene("Middle Billy Goat Gruff", "meadow_gorge", mood="sneaky", title="Middle Billy Goat Gruff")
    _gorge(s)
    s.actor("big", "goat", BIG_X, DECK, K_B, face=1, flat=True, **GOAT_B).actor("mid", "goat", MID_X, DECK, K_M, face=1, flat=True, **GOAT_M)
    s.actor("lit", "goat", RLIT_X, DECK, K_S, face=-1, flat=True, **GOAT_S).actor("troll", "troll", TROLL_X, POOL, K_T, face=-1, show=False, flat=True, **TROLL)
    s.nar("Next came Middle Billy Goat Gruff. Trip, trap! Trip, trap! Trip, trap!", ("walk", "mid", 560, DECK, {"at": 0.3, "dur": 4.4}),
          *_steps(K_M, 560 - MID_X, 4.4, at=0.3), ("pose", "lit", "eat"), ("pose", "big", "idle"), ("sfx", "munch", {"at": 0.8, "gain": 0.5}), ("sfx", "munch", {"at": 1.6, "gain": 0.5}))
    s.say("troll", TROLL_Q, ("show", "troll"), ("pose", "troll", "sly"), ("pose", "mid", "scared"), ("pose", "lit", "scared"), ("fx", "mark", "mid", 0, {"at": 0.3, "dur": 1.8, "text": "!"}))
    s.say("mid", "It is only me, Middle Billy Goat Gruff.", ("pose", "mid", "shrug"), ("pose", "troll", "idle"))
    s.say("mid", "I am going to the green hill, to eat some grass.", ("pose", "mid", "happy"))
    s.say("troll", TROLL_EAT, ("pose", "troll", "knock"), ("sfx", "thud", {"at": 0.25, "gain": 0.9}), ("pose", "mid", "scared"), ("fx", "sweat", "mid", 0, {"at": "30%", "dur": 3.0}))
    s.say("mid", "Please do not eat me! I am only a middle goat.", ("pose", "mid", "scared"), ("pose", "troll", "idle"))
    s.say("mid", "My big brother is coming soon. He is much bigger!", ("pose", "mid", "wave"))
    s.say("troll", "Even bigger? Hmm... I will wait! Off you go!", ("pose", "troll", "think"), ("pose", "mid", "idle"))
    s.nar("So Middle Billy Goat Gruff crossed the bridge, and joined his little brother. Munch, munch, munch!", ("walk", "mid", RMID_X, DECK, {"at": 0.3, "dur": 4.6}),
          *_steps(K_M, RMID_X - 560, 4.6, at=0.3, c0=560 - MID_X, gain=0.5), ("hide", "troll", {"at": 0.6}), ("pose", "big", "happy"), ("pose", "lit", "happy", {"at": -2.2}), ("hop", "lit", {"at": -2.2}),
          ("pose", "mid", "eat", {"at": -1.4}), ("pose", "lit", "eat", {"at": -1.4}), ("sfx", "munch", {"at": -1.2}), ("sfx", "munch", {"at": -0.7}), ("sfx", "munch", {"at": -0.2}), tail=0.5)

    # ---------------------------------------------------------------- 5 big billy goat gruff
    s = t.scene("Big Billy Goat Gruff", "meadow_gorge", mood="chase", title="Big Billy Goat Gruff")
    _gorge(s)
    s.actor("big", "goat", BIG_X, DECK, K_B, face=1, flat=True, **GOAT_B)
    s.actor("mid", "goat", RMID_X, DECK, K_M, face=-1, flat=True, **GOAT_M).actor("lit", "goat", RLIT_X, DECK, K_S, face=-1, flat=True, **GOAT_S)
    s.actor("troll", "troll", TROLL_X, POOL, K_T, face=-1, show=False, flat=True, **TROLL)
    s.nar("Last of all came Big Billy Goat Gruff. TRIP, TRAP! TRIP, TRAP! The old bridge shook and shook!", ("walk", "big", FIGHT_X, DECK, {"at": 0.3, "dur": 4.8}),
          *_steps(K_B, FIGHT_X - BIG_X, 4.8, at=0.3, heavy=True), ("set", "bridge", "shake", 1.0, {"at": 2.2, "dur": 0.4}), ("cam", 640, 380, 1.1, {"at": 1.0, "dur": 3.5}),
          ("pose", "lit", "scared", {"at": "55%"}), ("pose", "mid", "scared", {"at": "55%"}))
    s.say("troll", "WHO is that, stomping over MY bridge?", ("set", "bridge", "shake", 0.0, {"at": 0.0, "dur": 0.4}), ("show", "troll", {"at": 0.0}), ("cam", 640, 360, 1.0, {"at": 0.0, "dur": 0.9}),
          ("walk", "troll", TROLL_UP, DECK, {"at": 0.5, "dur": 0.7, "pose": "jump"}), ("hop", "troll", {"at": 0.5}), ("scale", "troll", 1.12, {"at": 0.5, "dur": 0.7}),
          ("fx", "dust", TROLL_UP, 452, {"at": 1.2, "dur": 1.0, "size": 1.3}), ("pose", "troll", "sly", {"at": 1.25}), lead=1.5)
    s.say("big", "It is I, Big Billy Goat Gruff!", ("pose", "big", "proud"))
    s.say("big", "I am going to cross your bridge!", ("pose", "big", "idle"))
    s.say("troll", TROLL_EAT, ("pose", "troll", "knock"), ("sfx", "thud", {"at": 0.25, "gain": 0.9}))
    s.say("big", "Oh no, you are not! I have big horns, and I am brave!", ("pose", "big", "sly"))
    s.say("lit", "Go, big brother, go!", ("pose", "lit", "cheer"), ("hop", "lit", {"at": "30%"}), ("pose", "mid", "cheer"))
    s.nar("Big Billy Goat Gruff lowered his horns, and ran at the troll!", ("pose", "troll", "scared", {"at": -1.2}), ("walk", "big", HIT_X, DECK, {"at": -1.0, "dur": 0.9, "pose": "run"}),
          *_steps(K_B, HIT_X - FIGHT_X, 0.9, at=-1.0, c0=FIGHT_X - BIG_X, heavy=True), ("cam", 700, 370, 1.12, {"at": -1.6, "dur": 1.4}))
    s.nar("BONK! Up, up, up went the troll, high into the air!", ("fx", "burst", HIT_X + 95, 300, {"at": 0.0, "dur": 1.4, "text": "BONK!", "size": 0.85}),
          ("set", "bridge", "shake", 1.0, {"at": 0.0, "dur": 0.1}), ("set", "bridge", "shake", 0.0, {"at": 0.8, "dur": 0.4}),
          ("walk", "troll", TROLL_UP + 110, -40, {"at": 0.05, "dur": 1.3, "pose": "scared"}), ("pose", "big", "proud", {"at": 0.3}), ("pose", "lit", "surprised", {"at": 0.3}),
          ("pose", "mid", "surprised", {"at": 0.3}), ("walk", "big", WIN_X, DECK, {"at": 0.9, "dur": 3.2, "pose": "walk"}),
          *_steps(K_B, WIN_X - HIT_X, 3.2, at=0.9, c0=HIT_X - BIG_X, heavy=True, gain=0.42))
    s.nar("And down, down, down he fell, SPLASH, into the water!", ("face", "big", -1, {"at": 0.0}), ("cam", 640, 360, 1.0, {"at": 0.0, "dur": 1.0}),
          ("walk", "troll", 790, POOL, {"at": -2.7, "dur": 0.9, "pose": "scared"}), ("scale", "troll", 1.0, {"at": -2.7, "dur": 0.9}),
          ("fx", "splash", 765, 672, {"at": -1.8, "dur": 1.2}), ("fx", "splash", 820, 672, {"at": -1.8, "dur": 1.2, "sfx": False}),
          ("fx", "burst", 790, 520, {"at": -1.8, "dur": 1.6, "text": "SPLASH!", "color": "#3E9BE8", "sfx": "splash"}), ("pose", "troll", "dizzy", {"at": -1.7}),
          ("fx", "dizzy", "troll", 0, {"at": -1.6, "dur": 3.0}), ("pose", "big", "idle", {"at": -1.7}), ("pose", "lit", "cheer", {"at": -1.0}), ("pose", "mid", "cheer", {"at": -1.0}))
    s.say("troll", "Ouch! I am sorry that I was so mean!", ("pose", "troll", "sad"), ("pose", "big", "idle"), ("pose", "lit", "idle"), ("pose", "mid", "idle"))
    s.say("big", "Be kind, and others will be kind to you!", ("pose", "big", "proud"))
    s.say("troll", "I will! I promise! Thank you!", ("pose", "troll", "happy"), ("fx", "hearts", "troll", 0, {"at": "30%", "dur": 3.0}), ("pose", "big", "happy"), ("pose", "lit", "happy"), ("pose", "mid", "happy"))
    s.nar("And the three brothers were together again!", ("pose", "troll", "wave", {"at": 0.3}), ("pose", "big", "cheer", {"at": "40%"}), ("hop", "big", {"at": "40%"}), ("pose", "mid", "cheer", {"at": "55%"}),
          ("hop", "mid", {"at": "55%"}), ("pose", "lit", "cheer", {"at": "70%"}), ("hop", "lit", {"at": "70%"}), ("fx", "hearts", "mid", 0, {"at": "60%", "dur": 3.0}), tail=0.5)

    # ---------------------------------------------------------------- 6 the green hill
    s = t.scene("The green hill", "meadow_gorge_dusk", mood="calm", title="The green hill")
    _gorge(s)
    s.actor("big", "goat", WIN_X, DECK, K_B, face=-1, flat=True, **GOAT_B).actor("mid", "goat", RMID_X, DECK, K_M, face=-1, flat=True, **GOAT_M)
    s.actor("lit", "goat", RLIT_X, DECK, K_S, face=-1, flat=True, **GOAT_S).actor("troll", "troll", TROLL_X, POOL, K_T, face=1, show=False, flat=True, **TROLL)
    s.nar("And on the sweet, green hill, the three billy goats ate, and ate, and ate, until their tummies were full.",
          ("pose", "lit", "eat"), ("pose", "mid", "eat"), ("pose", "big", "eat"), ("sfx", "munch", {"at": 0.8}), ("sfx", "munch", {"at": 1.8}), ("sfx", "munch", {"at": 2.8}),
          ("sfx", "munch", {"at": 3.8}), ("fx", "sparkle", 1090, 330, {"at": 0.4, "dur": 5.0, "r": 200}))
    s.say("lit", "Yum, yum! This grass is the best!", ("pose", "lit", "happy"), ("hop", "lit", {"at": "40%"}), ("pose", "mid", "eat"), ("pose", "big", "eat"))
    s.say("mid", "Thank you, big brother, for being so brave!", ("pose", "mid", "happy"), ("pose", "lit", "eat"))
    s.say("big", "We did it together, brothers!", ("pose", "big", "cheer"), ("hop", "big", {"at": "40%"}), ("pose", "mid", "eat"), ("fx", "hearts", "big", 0, {"at": "30%", "dur": 3.0}))
    s.nar("And the troll? He was never mean again. Now he says hello to everyone who crosses his bridge.", ("pose", "big", "happy"), ("pose", "mid", "happy"), ("pose", "lit", "happy"),
          ("show", "troll", {"at": "40%"}), ("pose", "troll", "wave", {"at": "40%"}), ("fx", "hearts", "troll", 0, {"at": "62%", "dur": 3.0}))
    s.say("troll", "Hello, friends! Have a nice day!", ("pose", "troll", "wave"), ("pose", "big", "wave"), ("pose", "mid", "wave"), ("pose", "lit", "wave"))
    s.nar("Snip, snap, snout, this tale is told out!", ("fx", "sparkle", 640, 300, {"at": 0.2, "dur": 4.0, "r": 400}), ("pose", "troll", "happy"), tail=0.8)

    _outro(t, "Remember, little ones: be kind to others, and be brave when you need to be.", caption="Be kind, and be brave!")
    return t


# ================================================================================================ the enormous turnip
KID = dict(dress="#FF8FA3", hair="#7B4A2A")                                   # the little girl
BEAR_T = dict(fur="#7A4A25", extra="bib", outfit="#3E8EDE")
TN_X, TN_Y, TN_K = 225, 636, 1.3                                              # the turnip's garden bed: the middle of the bed on the ground, and its size
# everybody who pulls, nearest to the turnip first: id, kind, feet x, size, style (they all face the turnip, face -1)
LINE = [("gpa", "girl", 500, 1.0, OLD_M), ("gma", "girl", 606, 0.95, OLD_W), ("kid", "girl", 698, 0.8, KID), ("pig", "pig", 792, 0.9, FARM_PIG),
        ("hare", "hare", 888, 0.95, {}), ("bear", "bear", 988, 1.0, BEAR_T), ("pip", "pip", 1105, 0.85, {"zy": 900})]
LINE_Y = {"gpa": 650, "gma": 650, "kid": 650, "pig": 650, "hare": 650, "bear": 654, "pip": 658}
HEAVE = "Heave-ho! Heave-ho!"
STUCK = "But the turnip was still stuck!"
SOUP_SEAT = {"gpa": 280, "gma": 395, "kid": 490, "pig": 790, "hare": 890, "bear": 1005, "pip": 1125}     # where everybody sits at the soup pot
ARRIVE = {"gma": (300, None), "kid": (300, None), "pig": (300, None), "hare": (230, "jump"), "bear": (200, None), "pip": (260, None)}     # speed, walking pose


def _come(new, slot):
    """The act that brings a friend from the right edge of the screen to their place in the line."""
    speed, pose = ARRIVE[new]
    return ("walk", new, slot, LINE_Y[new], dict(at=0.3, speed=speed, **({"pose": pose} if pose else {})))


def _hand(x, y, k, lean=11.0, arm=100.0):
    """Where the front hand of a girl-shaped puller (facing left) is in the "pull" pose (see storyart.pose_for and storyart.girl)."""
    a, ln = math.radians(arm), math.radians(lean)
    ex, ey = -(30.0 + math.sin(a) * 40.0), -134.0 + math.cos(a) * 40.0
    return x + (ex * math.cos(ln) - ey * math.sin(ln)) * k, y + (ex * math.sin(ln) + ey * math.cos(ln)) * k


def _grip(px, py, pk, tx=TN_X, ty=TN_Y, tk=TN_K):
    """The turnip's gx, gy (in its own units): its bunch of leaves ends in the front hand of the puller at (px, py), size pk."""
    hx, hy = _hand(px, py, pk)
    return (hx - tx) / tk, (hy - ty) / tk


def _turnip(s, grow=1.0, bend=0.0, **st):
    gx, gy = _grip(LINE[0][2], LINE_Y["gpa"], LINE[0][3])
    return s.prop("tn", "turnip", TN_X, TN_Y, TN_K, grow=grow, bend=bend, gx=gx, gy=gy, gsw=8.0, **st)


def _line(s, upto):
    """The pulling line on a scene: the first `upto` friends stand in their places, everybody else waits out of sight, on the right."""
    for j, (aid, kind, x, k, style) in enumerate(LINE):
        s.actor(aid, kind, x if j < upto else 1500 + 160 * (j - upto), LINE_Y[aid], k, face=-1, flat=True, **style)


def _poses(ids, pose, **o):
    return [("pose", i, pose, dict(o)) if o else ("pose", i, pose) for i in ids]


def _above(j):
    """How far above the middle of the head of LINE[j] a number sits."""
    _aid, kind, _x, k, _st = LINE[j]
    return -(0.22 * HEAD[kind] * k + 46.0)


def _round(s, j, call, came, shout, wob, stuck=True):
    """One more friend joins the line (LINE[j]): the friend before calls, the new friend comes (and a number tells how many pull now),
    they all heave, and the turnip is still stuck."""
    new, _kind, slot, _k, _st = LINE[j]
    ids = [a[0] for a in LINE[:j + 1]]
    s.say(LINE[j - 1][0], call, *_poses(ids[:-1], "grip"), tail=0.3)
    s.nar(came, _come(new, slot), ("fx", "mark", new, _above(j), {"at": "58%", "dur": 1.8, "text": str(j + 1)}), *_poses(ids[:-1], "grip"), tail=0.3)
    if shout:
        s.say(new, shout, *_poses(ids, "pull"), ("set", "tn", "wobble", wob, {"at": 0.0, "dur": 0.5}), ("sfx", "creak", {"at": "20%", "gain": 0.4}), ("sfx", "creak", {"at": "65%", "gain": 0.4}), tail=0.3)
    if stuck:
        s.nar(STUCK, *_poses(ids, "grip"), ("set", "tn", "wobble", 0.0, {"at": 0.0, "dur": 0.6}), ("fx", "sweat", new, 0, {"at": 0.2, "dur": 3.0}), tail=0.35)


def _cheer_scene(t, title):
    """The meadow after the turnip is out: the six friends in a row, Pip flying above them, the turnip lying next to its hole."""
    s = t.scene("Hooray, we did it!", "meadow_open", mood="triumph", title=title)
    _turnip(s, bend=0.0, out=1.0)
    cheer_x = {"gpa": 645, "gma": 740, "kid": 820, "pig": 905, "hare": 990, "bear": 1090}
    for aid, kind, x, k, style in LINE[:6]:
        s.actor(aid, kind, cheer_x[aid], LINE_Y[aid], k, face=-1, flat=True, **style)
    s.actor("pip", "pip", 1185, 350, 0.85, face=-1, flat=True, zy=900)                       # Pip flies above everybody
    return s


def enormous_turnip(lang="en"):
    t = Tale("tale-enormous-turnip", "The Enormous Turnip | Fairy Tale Story for Kids | Bibi Buzz TV",
             "Heave-ho! Heave-ho! Watch the classic fairy tale of The Enormous Turnip: a kind old grandpa plants a tiny seed, and it grows into the biggest turnip in the whole wide world. "
             "Grandma, a little girl, a pig, a hare, a big bear and a tiny ladybug come to help him pull. Can they pull it up, all together? A gentle, colorful animated story in simple "
             "English for toddlers and preschoolers.",
             TAGS + ["enormous turnip", "the enormous turnip", "giant turnip", "the giant turnip story", "heave ho", "teamwork story"],
             {"nar": NAR, "gpa": ("en-US-ChristopherNeural", "-8%", "-6Hz"), "gma": (ARIA, "-12%", "-6Hz"), "kid": (ANA, "+2%", "+18Hz"),
              "pig": (ARIA, "+4%", "+20Hz"), "hare": ("en-US-EricNeural", "+4%", "+10Hz"), "bear": (GUY, "-14%", "-22Hz"), "pip": (ANA, "+8%", "+34Hz")}, lang=lang)
    t.bubble_tint = {"gpa": "#E9DDFF", "gma": "#DFF4DF", "kid": "#FFE3EE", "pig": "#FFEFC4", "hare": "#FFF0DC", "bear": "#EADBC8", "pip": "#FFE0E0"}
    gx, gy = _grip(560, 712, 1.25, 250, 706, 1.45)
    t.cover = dict(bg="meadow_open", title=("THE ENORMOUS", "TURNIP"), size=104, gap=108,
                   props=[("tn", "turnip", 250, 706, 1.45, dict(grow=1.0, bend=1.0, gx=gx, gy=gy))],
                   actors=[("gpa", "girl", 560, 712, 1.25, -1, "pull", OLD_M), ("gma", "girl", 690, 712, 1.15, -1, "pull", OLD_W), ("kid", "girl", 800, 712, 0.95, -1, "pull", KID),
                           ("pig", "pig", 915, 712, 1.1, -1, "pull", FARM_PIG), ("hare", "hare", 1035, 712, 1.15, -1, "pull", {}), ("bear", "bear", 1165, 716, 1.2, -1, "pull", BEAR_T)])
    _intro(t, ("THE ENORMOUS", "TURNIP"), "Today's story is... The Enormous Turnip!")

    # ---------------------------------------------------------------- 1 grandpa plants a seed
    s = t.scene("Grandpa's garden", "meadow_open", mood="happy", title="Grandpa plants a seed")
    s.prop("tn", "turnip", TN_X, TN_Y, TN_K, grow=0.0)
    s.actor("gpa", "girl", 1180, 650, 1.0, face=-1, flat=True, **OLD_M)
    s.nar("Once upon a time, there lived a kind old grandpa. He had a big, beautiful garden.", ("walk", "gpa", 310, 650, {"fit": True}), ("pose", "gpa", "happy", {"at": "70%"}))
    s.nar("One sunny morning, Grandpa dug a little hole, and planted a tiny seed.", ("pose", "gpa", "plant"), ("fx", "dust", 250, 654, {"at": "45%", "dur": 1.0, "size": 0.7}))
    s.say("gpa", "Grow, little turnip, grow! Grow big and strong!", ("pose", "gpa", "plant"), ("set", "tn", "grow", 0.22, {"at": "55%", "dur": 1.2}),
          ("fx", "sparkle", TN_X, 590, {"at": "55%", "dur": 2.6, "r": 120}))
    s.nar("The sun shone, and the rain fell. And the little turnip grew, and grew.", ("pose", "gpa", "happy", {"at": 0.3}), ("set", "tn", "grow", 0.55, {"at": 0.4, "dur": 4.0}),
          ("fx", "sparkle", TN_X, 520, {"at": 0.5, "dur": 4.0, "r": 200}))
    s.nar("It grew, and grew, and GREW! It was the biggest turnip in the whole wide world!", ("pose", "gpa", "surprised", {"at": 0.4}), ("set", "tn", "grow", 1.0, {"at": 0.3, "dur": 4.4}),
          ("sfx", "whoosh", {"at": 0.3, "gain": 0.6}), ("fx", "sparkle", TN_X, 450, {"at": 0.3, "dur": 5.0, "r": 260}), ("walk", "gpa", 500, 650, {"at": 1.0, "dur": 3.6, "keepface": True}), tail=0.5)
    s.say("gpa", "Wow! What an enormous turnip! Let me pull it up!", ("pose", "gpa", "cheer"), ("hop", "gpa", {"at": "45%"}))

    # ---------------------------------------------------------------- 2 pull, pull, pull (grandpa, grandma, the little girl, the pig, the hare)
    s = t.scene("Pull, pull, pull!", "meadow_open", mood="happy", title="Pull, pull, pull!")
    _turnip(s)
    _line(s, 1)
    s.nar("So Grandpa took hold of the turnip's leaves. He pulled, and he pulled, and he pulled!", ("pose", "gpa", "grip"), ("set", "tn", "bend", 1.0, {"at": "20%", "dur": 0.7}),
          ("pose", "gpa", "pull", {"at": "50%"}), ("set", "tn", "wobble", 0.3, {"at": "50%", "dur": 0.6}), ("sfx", "creak", {"at": "55%", "gain": 0.4}))
    s.say("gpa", HEAVE, ("pose", "gpa", "pull"), ("set", "tn", "wobble", 0.35, {"at": 0.0, "dur": 0.4}), ("sfx", "creak", {"at": "20%", "gain": 0.4}), ("sfx", "creak", {"at": "65%", "gain": 0.4}), tail=0.3)
    s.nar("But the turnip did not move. It was stuck, stuck, stuck!", ("pose", "gpa", "grip"), ("set", "tn", "wobble", 0.0, {"at": 0.0, "dur": 0.6}), ("fx", "sweat", "gpa", 0, {"at": 0.2, "dur": 3.5}))
    _round(s, 1, "Grandma! Grandma! Please come and help me!", "Grandma came running. Now there were two friends pulling the turnip!", HEAVE, 0.45)
    _round(s, 2, "Little girl! Please come and help us!", "The little girl came running. Now there were three friends pulling the turnip!", HEAVE, 0.55)
    _round(s, 3, "Piggy! Piggy! Please come and help us!", "The pig came trotting. Now there were four friends pulling the turnip!", "Oink, oink! Heave-ho! Heave-ho!", 0.65)
    _round(s, 4, "Hare! Hare! Please come and help us!", "The hare came hopping. Now there were five friends pulling the turnip!", HEAVE, 0.75)

    # ---------------------------------------------------------------- 3 little Pip helps
    s = t.scene("Little Pip helps", "meadow_open", mood="chase", title="Little Pip helps")
    _turnip(s, bend=1.0)
    _line(s, 5)
    allp = [a[0] for a in LINE]
    s.say("hare", "Big Bear! Please come and help us!", *_poses(allp[:5], "grip"), tail=0.3)
    s.nar("The big bear came stomping. Now there were six friends pulling the turnip!", _come("bear", LINE[5][2]), ("fx", "mark", "bear", _above(5), {"at": "58%", "dur": 1.8, "text": "6"}),
          ("fx", "dust", 1260, 668, {"at": 1.5, "dur": 1.0, "size": 1.2}), ("fx", "dust", 1160, 668, {"at": 2.0, "dur": 1.0, "size": 1.2}),
          ("fx", "dust", 1060, 668, {"at": 2.5, "dur": 1.0, "size": 1.2}), *_poses(allp[:5], "grip"), tail=0.3)
    s.say("bear", HEAVE, *_poses(allp[:6], "pull"), ("set", "tn", "wobble", 0.85, {"at": 0.0, "dur": 0.5}), ("sfx", "creak", {"at": "20%", "gain": 0.45}), ("sfx", "creak", {"at": "65%", "gain": 0.45}), tail=0.3)
    s.nar("But the turnip was still stuck! It was stuck, stuck, stuck!", *_poses(allp[:6], "grip"), ("set", "tn", "wobble", 0.0, {"at": 0.0, "dur": 0.6}), ("fx", "sweat", "bear", 0, {"at": 0.2, "dur": 3.5}), tail=0.35)
    s.say("bear", "Little Pip! Please come and help us!", *_poses(allp[:6], "grip"), tail=0.3)
    s.nar("Little Pip came flying. Now there were seven friends pulling the turnip!", _come("pip", LINE[6][2]), ("hop", "pip", {"at": 1.0}), ("hop", "pip", {"at": 1.8}),
          ("fx", "mark", "pip", _above(6), {"at": "58%", "dur": 1.8, "text": "7"}), *_poses(allp[:6], "grip"), tail=0.3)
    s.say("pig", "Pip is so tiny. Can Pip really help?", *_poses(allp[:6], "grip"), ("pose", "pig", "think"), tail=0.3)
    s.say("pip", "Yes, I can! I am small, but I am strong!", *_poses(allp[:6], "grip"), ("hop", "pip", {"at": "35%"}), tail=0.3)
    s.nar("Now everyone held on tight, and they all pulled together!", *_poses(allp, "strain"), ("set", "tn", "wobble", 0.8, {"at": 0.3, "dur": 1.0}),
          ("cam", 620, 390, 1.06, {"at": 0.3, "dur": 3.2}), ("sfx", "creak", {"at": "50%", "gain": 0.5}))
    s.say("pip", "One, two, three... HEAVE-HO!", *_poses(allp, "strain"), ("set", "tn", "wobble", 1.0, {"at": 0.0, "dur": 0.6}), ("sfx", "creak", {"at": "30%", "gain": 0.5}),
          ("sfx", "creak", {"at": "75%", "gain": 0.55}), tail=0.3)
    s.nar("The turnip creaked, and it cracked. And then... POP!", *_poses(allp, "strain"), ("sfx", "creak", {"at": "15%", "gain": 0.5}), ("sfx", "creak", {"at": "42%", "gain": 0.55}),
          *_poses(allp[1:], "surprised", at="86%"), ("pose", "gpa", "surprised", {"at": "86%"}), ("set", "tn", "bend", 0.0, {"at": "86%", "dur": 0.12}),
          ("set", "tn", "out", 1.0, {"at": "86%", "dur": 1.2}), ("set", "tn", "wobble", 0.0, {"at": "86%", "dur": 0.2}),
          ("fx", "burst", TN_X + 40, 400, {"at": "86%", "dur": 1.5, "text": "POP!", "sfx": "pop"}), ("fx", "dust", TN_X, 664, {"at": "86%", "dur": 1.0, "size": 1.6, "sfx": False}),
          ("fx", "dust", TN_X + 195, 668, {"at": "86%+1.0", "dur": 1.0, "size": 1.3}), ("cam", 640, 360, 1.0, {"at": "86%", "dur": 0.8}), tail=0.2)
    falls = [("gpa", 80, "8%"), ("gma", 76, "22%"), ("kid", 84, "36%"), ("pig", 72, "50%"), ("hare", 86, "64%"), ("bear", 78, "78%")]
    acts = [("pose", "pip", "surprised"), ("hop", "pip", {"at": "10%"}), ("move", "pip", LINE[6][2], 500, {"at": "25%", "dur": 0.7})]
    for aid, deg, when in falls:                                            # everybody falls down like dominoes (the dust is silent: the thuds come with the bumps)
        _a, _kd, fx_, fk, _s = LINE[allp.index(aid)]
        acts += [("tilt", aid, deg, {"at": when, "dur": 0.4}), ("fx", "dust", fx_ + 140 * fk, 668, {"at": when + "+0.38", "dur": 1.0, "size": 0.8 + 0.3 * fk, "sfx": False})]
    s.nar("Out flew the turnip! And everybody fell down.", *acts, tail=0.3)
    acts = []
    for (aid, deg, _w), pct in zip(falls, (4, 21, 38, 55, 72, 88)):         # six "bump"s: one friend bounces on the ground with every word
        _a, _kd, fx_, fk, _s = LINE[allp.index(aid)]
        acts += [("tilt", aid, deg - 11, {"at": "%d%%-0.12" % pct, "dur": 0.12}), ("tilt", aid, deg, {"at": "%d%%" % pct, "dur": 0.16}),
                 ("fx", "dust", fx_ + 140 * fk, 668, {"at": "%d%%" % pct, "dur": 0.9, "size": 0.7 + 0.3 * fk})]
    s.nar("Bump, bump, bump, bump, bump, bump!", *acts, tail=0.3)
    s.nar("Nobody was hurt. They were just a little bit dizzy.", *_poses(allp[:6], "dizzy"), ("pose", "pip", "surprised"), tail=0.3)
    acts = [("move", "pip", LINE[6][2], LINE_Y["pip"], {"at": 0.9, "dur": 0.6}), ("hop", "pip", {"at": 1.5})]
    for aid, at in (("gpa", 0.0), ("gma", 0.2), ("kid", 0.4), ("pig", 0.6), ("hare", 0.8), ("bear", 1.0)):
        acts += [("tilt", aid, 0, {"at": at, "dur": 0.5}), ("pose", aid, "cheer", {"at": at + 0.3})]
    s.wait(1.8, *acts)
    s.say("bear", "Ha ha ha! We did it! We pulled up the enormous turnip!", *_poses(allp[:6], "laugh"), ("pose", "bear", "laugh"), tail=0.4)

    # ---------------------------------------------------------------- 4 hooray (and counting the friends)
    s = _cheer_scene(t, "Hooray, we did it!")
    s.say("pip", "Hooray! Even a tiny friend can help!", *_poses(allp[:6], "cheer"), ("hop", "pip", {"at": "30%"}), ("fx", "confetti", 0, 0, {"at": 0.3, "dur": 60.0}))
    s.nar("The tiniest friend had made a big difference!", *_poses(allp[:6], "happy"), ("fx", "sparkle", 640, 360, {"at": 0.2, "dur": 4.0, "r": 360}), ("fx", "hearts", "pip", 0, {"at": 0.4, "dur": 3.5}))
    s.nar("Let us count the friends who helped!", *_poses(allp[:6], "happy"), ("hop", "pip", {"at": "60%"}))
    for i, (aid, word) in enumerate(zip(allp, ("One!", "Two!", "Three!", "Four!", "Five!", "Six!", "Seven!"))):      # the numbers stay until the scene ends
        s.nar(word, ("hop", aid, {"at": 0.05}), ("fx", "mark", aid, _above(i) - (18 if aid == "pip" else 0), {"at": 0.0, "dur": 60.0, "text": str(i + 1)}), *_poses(allp[:6], "happy"), tail=0.32)
    s.nar("Seven good friends, and one enormous turnip!", *[("hop", aid, {"at": "%d%%" % (20 + 9 * j)}) for j, aid in enumerate(allp)], *_poses(allp[:6], "cheer"),
          ("fx", "sparkle", 640, 330, {"at": 0.2, "dur": 3.0, "r": 380}), tail=0.3)
    s = _cheer_scene(t, None)                                               # the same picture without the numbers (a scene change nobody notices)
    s.say("gma", "Thank you, my friends! Let us go home, and cook some turnip soup!", ("pose", "gma", "cheer"), ("hop", "gma", {"at": "40%"}), *_poses(["gpa", "kid", "pig", "hare", "bear"], "happy"),
          ("hop", "pip", {"at": "20%"}), ("fx", "confetti", 0, 0, {"at": 0.0, "dur": 60.0}), tail=0.5)

    # ---------------------------------------------------------------- 5 turnip soup
    s = t.scene("Turnip soup", "meadow_dusk", mood="triumph", title="Turnip soup for everyone")
    s.prop("pot", "pot", 640, 660, 1.05)
    for aid, kind, x, k, style in LINE:
        s.actor(aid, kind, SOUP_SEAT[aid], LINE_Y[aid] - 8, k, face=1 if SOUP_SEAT[aid] < 640 else -1, flat=True, **style)
    s.nar("That evening, Grandma cooked a big pot of yummy turnip soup.", ("fx", "steam", 640, 470, {"at": 0.0, "dur": 60.0}), ("pose", "gma", "happy"), ("fx", "sparkle", 640, 470, {"at": 0.4, "dur": 3.0, "r": 150}))
    names = ["gpa", "gma", "kid", "pig", "hare", "bear", "pip"]
    s.nar("There was enough for everyone: Grandpa, Grandma, the little girl, the pig, the hare, the big bear, and tiny Pip.",
          *[("hop", aid, {"at": "%d%%" % (18 + 10 * i)}) for i, aid in enumerate(names)], *_poses(names[:6], "happy"))
    s.say("kid", "Mmm! This turnip soup is so yummy!", *_poses(["gpa", "gma", "kid", "pig", "hare", "bear"], "eat"), ("sfx", "gulp", {"at": "80%", "gain": 0.6}))
    s.say("bear", "It is the best soup in the whole world!", ("pose", "bear", "eat"), ("sfx", "munch", {"at": "30%", "gain": 0.6}))
    s.nar("They all ate, and ate, and ate. Yum, yum, yum!", ("sfx", "munch", {"at": "35%", "gain": 0.6}), ("sfx", "munch", {"at": "55%", "gain": 0.6}), ("sfx", "gulp", {"at": "80%", "gain": 0.6}),
          ("fx", "hearts", "gma", 0, {"at": 0.3, "dur": 4.0}))
    s.nar("And from that day on, the friends always helped each other.", *_poses(names[:6], "happy"), ("fx", "sparkle", 640, 330, {"at": 0.2, "dur": 4.0, "r": 380}), ("hop", "pip", {"at": "50%"}), tail=0.8)

    _outro(t, "Remember, little ones: when we work together, even the biggest job becomes easy.", caption="Together, big jobs become easy!")
    return t


# ================================================================================================ stone soup
SS_X, SS_Y, SS_K = 640, 664, 1.0                 # the soup pot (the middle of its fire on the ground)
SS_FOX = 470                                     # the fox stands on the left of the pot
SS_GIVE = 840                                    # a friend stands here and throws a vegetable into the pot
SS_MOUTH = (SS_X - 10, SS_Y - 150 * SS_K)        # the middle of the soup, where the vegetables land
FOX_T = dict(fur="#E8893A", scarf="#3E8EDE")     # the hungry traveller
PIG_V = dict(outfit="#8A6BD6", hat_kind="cap", hat_color="#FF8A3D")
GOAT_V = dict(fur="#F7F1E3", scarf="#FF6B8B", horns=0.8)
# the friends who bring a vegetable: id, kind, size, style, how they walk in, the vegetable, and the six lines of their visit
SS_GUESTS = [
    dict(id="hare", kind="hare", k=0.95, style={}, how="jump", veg="carrot", cook=0.2,
         arrive="A hare came hopping by.", hello="Hello, Fox! What are you cooking?", offer="I am making stone soup! Would you like to help?",
         give="Yes, please! I have a carrot for your soup.", plop="Plop! In went a bright orange carrot.", taste="Mmm! It is getting yummy. Please come back for dinner!"),
    dict(id="pig", kind="pig", k=0.9, style=PIG_V, how=None, veg="potato", cook=0.4,
         arrive="A pig came trotting by.", hello="Hello, Fox! What smells so good?", offer="It is my stone soup! Would you like to help?",
         give="Oink, oink! I have a potato for your soup.", plop="Plop! In went a big brown potato.", taste="Mmm! It is getting yummier. Please come back for dinner!"),
    dict(id="goat", kind="goat", k=0.95, style=GOAT_V, how=None, veg="cabbage", cook=0.6,
         arrive="A goat came skipping by.", hello="Hello, Fox! Is that soup made from a stone?", offer="Yes, it is! Would you like to help?",
         give="Maa, maa! I have a cabbage for your soup.", plop="Plop! In went a big green cabbage.", taste="Mmm! It smells so good. Please come back for dinner!"),
    dict(id="gma", kind="girl", k=0.95, style=OLD_W, how=None, veg="onion", cook=0.8,
         arrive="Then Granny came walking by.", hello="Hello, Fox! Soup from a stone? How wonderful!", offer="Would you like to help, Granny?",
         give="Of course, dear! I have an onion for your soup.", plop="Plop! In went a round, golden onion.", taste="Mmm! It smells just like home. Please come back for dinner!"),
    dict(id="kid", kind="girl", k=0.8, style=KID, how=None, veg="tomato", cook=1.0,
         arrive="Last of all, a little girl came running by.", hello="Hello, Fox! Can I help, too?", offer="Yes, please! Every friend can help.",
         give="I have a tomato for your soup!", plop="Plop! In went a juicy red tomato.", taste="Mmm! The soup is ready! Please tell everybody!"),
]
SS_COUNT = [("stone", "One! A smooth grey stone."), ("carrot", "Two! A bright orange carrot."), ("potato", "Three! A big brown potato."),
            ("cabbage", "Four! A big green cabbage."), ("onion", "Five! A round, golden onion."), ("tomato", "Six! A juicy red tomato.")]
SS_SEAT = {"hare": 260, "pig": 365, "fox": 470, "goat": 810, "gma": 915, "kid": 1020}      # where everybody sits at dinner
SS_VEGS = ["carrot", "potato", "cabbage", "onion", "tomato"]


def _ss_pot(s, done, stone=1.0, **st):
    """The soup pot of the stone soup with the vegetables of the first `done` guests already in it."""
    have = {v: 1.0 for v in SS_VEGS[:done]}
    return s.prop("pot", "pot", SS_X, SS_Y, SS_K, kind="stone", water=1.0, stone=stone, stir=1.0, cook=(SS_GUESTS[done - 1]["cook"] if done else 0.0), **have, **st)


def _ss_village(s, done):
    """The village: two cottages behind, the pot (with the vegetables of the first `done` guests in it), the vegetables waiting to be thrown, and the fox next to the pot."""
    s.prop("c1", "cottage", 175, 606, 0.78, wall="#FFF1D0", roof="#5FA8D3")
    s.prop("c2", "cottage", 1135, 606, 0.82, wall="#EAF4FF", roof="#D9654F")
    if done:
        _ss_pot(s, done)
    else:
        s.prop("pot", "pot", SS_X, SS_Y, SS_K, kind="stone", water=0.0, stone=0.0, stir=0.0, cook=0.0)
    for g in SS_GUESTS:
        k = g["k"]
        sx, sy = SS_GIVE - 26 * k, 650 - 110 * k
        s.prop("v_" + g["id"], "veg", sx, sy, 1.0, kind=g["veg"], u=0.0, dx=SS_MOUTH[0] - sx, dy=SS_MOUTH[1] - sy, h=150.0, turns=1.5, size=0.8)
    s.actor("fox", "wolf", SS_FOX, 650, 0.95, face=1, flat=True, **FOX_T)


def _ss_visit(s, g, steam=True):
    """One friend comes to the pot and throws a vegetable in (six beats)."""
    gid, k = g["id"], g["k"]
    walk = dict(at=0.2, speed=230 if g["how"] else 190)
    if g["how"]:
        walk["pose"] = g["how"]
    s.actor(gid, g["kind"], 1500, 650, k, face=-1, flat=True, **g["style"])
    s.nar(g["arrive"], ("walk", gid, SS_GIVE, 650, walk), tail=0.3)
    s.say(gid, g["hello"], ("pose", gid, "happy"), tail=0.3)
    s.say("fox", g["offer"], ("pose", "fox", "cheer", {"at": "30%"}), ("hop", "fox", {"at": "30%"}), ("pose", "fox", "idle", {"at": "92%"}), tail=0.3)
    s.say(gid, g["give"], ("pose", gid, "cheer", {"at": "55%"}), tail=0.2)
    s.nar(g["plop"], ("set", "v_" + gid, "u", 1.0, {"at": 0.0, "dur": 0.6}), ("set", "pot", g["veg"], 1.0, {"at": 0.52, "dur": 0.3}),
          ("sfx", "splash", {"at": 0.55, "gain": 0.5}), ("pose", gid, "happy", {"at": 1.0}), ("pose", "fox", "happy", {"at": 0.5}),
          ("fx", "sparkle", SS_MOUTH[0], SS_MOUTH[1] - 20, {"at": 0.55, "dur": 2.0, "r": 120}), lead=0.5, tail=0.3)       # (the vegetable lands as "Plop!" begins)
    s.say("fox", g["taste"], ("pose", "fox", "eat"), ("set", "pot", "cook", g["cook"], {"at": 0.0, "dur": 1.4}), ("sfx", "gulp", {"at": "70%", "gain": 0.6}),
          ("pose", "fox", "happy", {"at": "80%"}), ("walk", gid, 1500, 650, {"at": 0.4, "speed": 200, "pose": "walk"}), tail=0.3)


def stone_soup(lang="en"):
    t = Tale("tale-stone-soup", "Stone Soup | Fairy Tale Story for Kids | Bibi Buzz TV",
             "A hungry little fox has nothing to eat except a smooth, round stone. So he decides to make stone soup! One by one, a hare, a pig, a goat, Granny and a little girl bring "
             "a carrot, a potato, a cabbage, an onion and a tomato. Can a stone make a yummy soup? Watch the classic folk tale about sharing, in a gentle, colorful animated story "
             "in simple English for toddlers and preschoolers. Count the ingredients and learn the names of the vegetables, too!",
             TAGS + ["stone soup", "stone soup story", "sharing story", "kindness story", "vegetables for kids", "learn vegetables", "counting story"],
             {"nar": NAR, "fox": (GUY, "-4%", "+12Hz"), "hare": ("en-US-EricNeural", "+4%", "+10Hz"), "pig": (ARIA, "+4%", "+20Hz"),
              "goat": ("en-US-ChristopherNeural", "+6%", "+16Hz"), "gma": (ARIA, "-12%", "-6Hz"), "kid": (ANA, "+2%", "+18Hz")}, lang=lang)
    t.bubble_tint = {"fox": "#FFE4CC", "hare": "#FFF0DC", "pig": "#EDE4FF", "goat": "#FFE8F0", "gma": "#DFF4DF", "kid": "#FFE3EE"}
    full = dict(kind="stone", water=1.0, stone=1.0, cook=1.0, stir=1.0, **{v: 1.0 for v in SS_VEGS})
    t.cover = dict(bg="meadow_dusk", title=("STONE", "SOUP"), size=118, gap=116,
                   props=[("pot", "pot", 330, 712, 1.55, full),
                          ("v1", "veg", 150, 335, 1.0, dict(kind="carrot", rest=1.0, size=0.95)), ("v2", "veg", 255, 285, 1.0, dict(kind="onion", rest=1.0, size=0.95)),
                          ("v3", "veg", 330, 350, 1.0, dict(kind="cabbage", rest=1.0, size=0.95)), ("v4", "veg", 70, 235, 1.0, dict(kind="tomato", rest=1.0, size=0.95))],
                   actors=[("fox", "wolf", 690, 712, 1.35, 1, "cheer", dict(FOX_T)), ("hare", "hare", 840, 712, 1.1, -1, "happy", {}), ("pig", "pig", 970, 712, 1.1, -1, "happy", PIG_V),
                           ("goat", "goat", 1080, 712, 1.1, -1, "happy", GOAT_V), ("gma", "girl", 1180, 712, 1.0, -1, "happy", OLD_W)])
    _intro(t, ("STONE", "SOUP"), "Today's story is... Stone Soup!")

    # ---------------------------------------------------------------- 1 a hungry fox finds a stone
    s = t.scene("The long road", "meadow_open", mood="calm", title="A hungry fox")
    s.prop("stone", "stone", 905, 656, 1.0, show=True)
    s.actor("fox", "wolf", -160, 650, 0.95, face=1, flat=True, **FOX_T)
    s.nar("Once upon a time, a little fox walked down a long, long road.", ("walk", "fox", 330, 650, {"fit": True}))
    s.nar("He had walked all day, and he was very, very hungry.", ("pose", "fox", "tired", {"at": 0.3}))
    s.nar("His tummy went rumble, rumble, rumble!", ("pose", "fox", "sad", {"at": 0.2}), ("sfx", "rumble", {"at": "38%", "gain": 0.9}), ("sfx", "rumble", {"at": "66%", "gain": 0.9}), tail=0.7)
    s.say("fox", "Oh dear! I am so hungry. But I have no food at all.", ("pose", "fox", "sad"))
    s.nar("Then he saw something on the road. It was a smooth, round stone.", ("walk", "fox", 640, 650, {"at": 0.4, "speed": 170}), ("pose", "fox", "surprised", {"at": "55%"}),
          ("fx", "mark", 905, 520, {"at": "50%", "dur": 1.8, "text": "!"}))
    s.say("fox", "A stone! I know what I will do. I will make stone soup!", ("walk", "fox", 800, 650, {"at": 0.0, "speed": 170}), ("pose", "fox", "plant", {"at": 0.9}),
          ("hide", "stone", {"at": 1.7}), ("hold", "fox", "stone", {"at": 1.7}), ("pose", "fox", "cheer", {"at": 2.1}), ("hop", "fox", {"at": 2.3}), ("fx", "sparkle", 840, 440, {"at": 2.0, "dur": 2.0, "r": 160}))
    s.nar("So off he went, to find a village with a big, warm fire.", ("walk", "fox", 1480, 650, {"at": 0.3, "speed": 150, "pose": "walk"}), tail=0.3)

    # ---------------------------------------------------------------- 2 the stone goes into the pot, the hare and the pig help
    s = t.scene("The village", "meadow", mood="happy", title="Stone in the pot")
    _ss_village(s, 0)
    s.actor("fox", "wolf", -160, 650, 0.95, face=1, flat=True, hold="stone", **FOX_T)           # (the fox walks in from the left, with the stone)
    s.nar("Soon, the fox came to a little village.", ("walk", "fox", SS_FOX, 650, {"fit": True}))
    s.nar("In the middle of the village, there was a big, empty pot.", ("fx", "sparkle", SS_X, 520, {"at": 0.6, "dur": 2.4, "r": 150}))
    s.say("fox", "Hello, everybody! I am going to make stone soup!", ("pose", "fox", "cheer", {"at": "20%"}), ("hop", "fox", {"at": "20%"}))
    s.nar("First, he filled the pot with water. Splash!", ("set", "pot", "water", 1.0, {"at": "66%", "dur": 1.0}), ("sfx", "splash", {"at": "84%", "gain": 0.7}),
          ("fx", "sparkle", SS_X, 520, {"at": "84%", "dur": 2.0, "r": 130}))
    s.nar("Then he popped in the stone. Plop!", ("pose", "fox", "cheer", {"at": 0.0}), ("set", "pot", "stone", 1.0, {"at": "60%", "dur": 0.55}), ("hold", "fox", None, {"at": "56%"}),
          ("sfx", "splash", {"at": "60%+0.45", "gain": 0.55}), ("pose", "fox", "happy", {"at": "92%"}))
    s.nar("Now the fox stirred, and stirred, and stirred.", ("set", "pot", "stir", 1.0, {"at": 0.2, "dur": 0.6}), ("fx", "steam", SS_X, 470, {"at": 0.4, "dur": 60.0}), ("pose", "fox", "talk", {"at": 0.3}))
    s.say("fox", "Mmm, stone soup! It will be good. But a little help would make it even better.", ("pose", "fox", "think"))
    for g in SS_GUESTS[:2]:
        _ss_visit(s, g)

    # ---------------------------------------------------------------- 3 the goat and Granny help
    s = t.scene("The village", "meadow", mood="happy", title="More friends help")
    _ss_village(s, 2)
    s.nar("The fox stirred the pot, and the soup smelled better and better.", ("fx", "steam", SS_X, 470, {"at": 0.0, "dur": 60.0}), ("pose", "fox", "happy", {"at": 0.3}))
    for g in SS_GUESTS[2:4]:
        _ss_visit(s, g)

    # ---------------------------------------------------------------- 4 the little girl brings the last vegetable
    s = t.scene("The village", "meadow", mood="happy", title="The last vegetable")
    _ss_village(s, 4)
    s.nar("The soup was almost ready. It smelled so good!", ("fx", "steam", SS_X, 470, {"at": 0.0, "dur": 60.0}), ("fx", "hearts", "fox", 0, {"at": 0.3, "dur": 3.0}), tail=0.3)
    _ss_visit(s, SS_GUESTS[4])

    # ---------------------------------------------------------------- 5 dinner time (and counting what is in the soup)
    s = t.scene("Dinner time", "meadow_dusk", mood="triumph", title="Dinner time")
    s.prop("pot", "pot", SS_X, SS_Y, SS_K, kind="stone", water=1.0, stone=1.0, stir=1.0, cook=1.0, **{v: 1.0 for v in SS_VEGS})
    for i, (v, _line) in enumerate(SS_COUNT):
        s.prop("n%d" % i, "veg", 280 + 144 * i, 262, 1.0, kind=v, rest=1.0, pop=0.0, size=1.15)
    s.actor("fox", "wolf", SS_FOX, 650, 0.95, face=1, flat=True, **FOX_T)
    others = [g for g in SS_GUESTS]
    for g in others:
        left = SS_SEAT[g["id"]] < SS_X
        s.actor(g["id"], g["kind"], -200 if left else 1500, 650, g["k"], face=1 if left else -1, flat=True, **g["style"])
    s.say("fox", "The soup is ready! Dinner time, my friends!", ("pose", "fox", "cheer"), ("hop", "fox", {"at": "40%"}), ("fx", "steam", SS_X, 470, {"at": 0.0, "dur": 60.0}),
          ("fx", "sparkle", SS_X, 480, {"at": 0.3, "dur": 3.0, "r": 200}))
    arrive = [("hare", 0.2), ("pig", 0.9), ("kid", 0.2), ("gma", 0.9), ("goat", 1.6)]
    acts = []
    for gid, at in arrive:
        left = SS_SEAT[gid] < SS_X
        acts.append(("walk", gid, SS_SEAT[gid], 650, {"at": at, "speed": 250, "pose": "walk"}))
    s.nar("All the friends came back, with their bowls and spoons.", *acts, ("pose", "fox", "happy"), tail=0.5)
    s.say("goat", "Maa, maa! It smells so good!", ("pose", "goat", "happy"), tail=0.3)
    s.say("pig", "Oink, oink! I am so hungry!", ("pose", "pig", "happy"), tail=0.3)
    allsay = ["fox", "hare", "pig", "goat", "gma", "kid"]
    s.nar("They all tasted the soup. Yum, yum, yum!", *[("pose", a, "eat") for a in allsay], ("sfx", "munch", {"at": "30%", "gain": 0.6}), ("sfx", "munch", {"at": "55%", "gain": 0.6}),
          ("sfx", "gulp", {"at": "85%", "gain": 0.6}), ("fx", "hearts", "gma", 0, {"at": 0.4, "dur": 3.5}))
    s.say("hare", "This is the best soup I have ever tasted!", *[("pose", a, "happy") for a in allsay], ("hop", "hare", {"at": "50%"}))
    s.say("gma", "And it is made from a stone!", ("pose", "gma", "laugh"))
    s.say("fox", "A stone made the soup, but you made it the best! Thank you for sharing, my friends.", ("pose", "fox", "happy"), ("fx", "hearts", "fox", 0, {"at": "40%", "dur": 3.5}))
    s.nar("Let us count what is in the stone soup!", *[("pose", a, "happy") for a in allsay], ("fx", "sparkle", SS_X, 300, {"at": 0.3, "dur": 3.0, "r": 320}))
    for i, (v, line) in enumerate(SS_COUNT):                                  # the numbers and the vegetables stay until the scene ends
        x = 280 + 144 * i
        s.nar(line, ("set", "n%d" % i, "pop", 1.0, {"at": 0.05, "dur": 0.4}), ("fx", "mark", x, 168, {"at": 0.05, "dur": 60.0, "text": str(i + 1)}), tail=0.3)
    s.nar("Six yummy things, and six happy friends!", *[("hop", a, {"at": "%d%%" % (15 + 11 * j)}) for j, a in enumerate(allsay)], *[("pose", a, "cheer") for a in allsay],
          ("fx", "sparkle", SS_X, 330, {"at": 0.2, "dur": 3.0, "r": 380}), ("fx", "confetti", 0, 0, {"at": 0.4, "dur": 60.0}), tail=0.8)

    _outro(t, "Remember, little ones: when we share, there is always enough for everyone.", caption="Sharing is caring!")
    return t


# ================================================================================================ the magic porridge pot
MP_X, MP_Y, MP_K = 640, 640, 1.15                # the little magic pot stands here (a bit back, so that the girls can stand in front of it)
MAMA_P = dict(dress="#F08A3C", hair="#2E2A3A")                                 # the little girl's mother
OLD_P = dict(dress="#9B6BD6", hair="#E4E4EC", granny="#FFD84D")                # the kind old woman of the forest
MG_GO, MG_STOP = "Cook, little pot, cook!", "Stop, little pot, stop!"          # the magic words
MP_HOUSES = ((190, "#FFF1D0", "#5FA8D3"), (640, "#EAF4FF", "#D9654F"), (1090, "#FFE9E0", "#7B5EA7"))
MP_PARTY = [("kid", 300, "the little girl"), ("mama", 470, "Mama"), ("gpa", 830, "Grandpa"), ("gma", 985, "Granny"), ("nei", 1135, "the little neighbor")]      # (the party guests, left to right)


def _mp_flood(h, l=None, r=None, at=0.0, dur=1.4):
    """Acts that let the porridge on the floor rise to height h (and reach to l / r)."""
    acts = [("set", "fl", "h", h, {"at": at, "dur": dur})]
    if l is not None:
        acts.append(("set", "fl", "l", l, {"at": at, "dur": dur}))
    if r is not None:
        acts.append(("set", "fl", "r", r, {"at": at, "dur": dur}))
    return acts


def _mp_start(at="92%"):
    """Acts for the pot when somebody says the magic words 'Cook, little pot, cook!': it glows, rattles and starts to bubble."""
    return [("set", "pot", "glow", 1.0, {"at": at, "dur": 0.5}), ("set", "pot", "shake", 1.0, {"at": at, "dur": 0.3}), ("sfx", "blub", {"at": at, "gain": 0.8}),
            ("fx", "sparkle", MP_X, MP_Y - 100, {"at": at, "dur": 2.4, "r": 170})]


def magic_porridge_pot(lang="en"):
    t = Tale("tale-magic-porridge-pot", "The Magic Porridge Pot | Fairy Tale Story for Kids | Bibi Buzz TV",
             "A little girl and her mama are very hungry. In the forest, a kind old woman gives the girl a magic pot that cooks warm, sweet porridge. But when Mama forgets "
             "the magic words, the pot will not stop! The porridge fills the house, the street and the whole village. Can the little girl save the day? Watch the classic fairy "
             "tale about listening carefully and sharing, in a gentle, colorful animated story in simple English for toddlers and preschoolers. Count the houses and the bowls of porridge, too!",
             TAGS + ["magic porridge pot", "sweet porridge", "the magic pot", "sharing story", "listening story", "counting story", "porridge"],
             {"nar": NAR, "kid": (ANA, "+2%", "+18Hz"), "mama": (ARIA, "-4%", "-2Hz"), "old": (ARIA, "-14%", "-10Hz"),
              "gpa": ("en-US-ChristopherNeural", "-10%", "-14Hz"), "gma": (ARIA, "-12%", "-6Hz"), "nei": (ANA, "+10%", "+34Hz")}, lang=lang)
    t.bubble_tint = {"kid": "#FFE3EE", "mama": "#FFE9D2", "old": "#EBDDFF", "gpa": "#E6DDF7", "gma": "#DFF4DF", "nei": "#DDEEFF"}
    t.cover = dict(bg="meadow_dusk", title=("MAGIC", "POT"), size=118, gap=116,
                   props=[("pot", "mpot", 330, 712, 1.95, dict(fill=1.0, over=1.0, glow=1.0))],
                   actors=[("kid", "girl", 690, 712, 1.3, 1, "cheer", dict(KID)), ("mama", "girl", 850, 712, 1.25, -1, "surprised", dict(MAMA_P)),
                           ("gpa", "girl", 1000, 712, 1.1, -1, "surprised", dict(OLD_M)), ("gma", "girl", 1130, 712, 1.1, -1, "happy", dict(OLD_W))])
    _intro(t, ("MAGIC", "POT"), "Today's story is... The Magic Porridge Pot!")

    # ---------------------------------------------------------------- 1 a hungry home
    s = t.scene("A little house", "room", mood="calm", title="A hungry home")
    s.prop("tb", "table", 640, 650, 0.85, bowl1=0.0, bowl2=0.0, bowl3=0.0)
    s.actor("mama", "girl", 400, 652, 0.95, face=1, **MAMA_P)
    s.actor("kid", "girl", 880, 652, 0.95, face=-1, **KID)
    s.nar("Once upon a time, a little girl lived with her mother in a tiny house.", ("pose", "mama", "happy", {"at": 0.5}), ("pose", "kid", "happy", {"at": 0.5}),
          ("pose", "mama", "idle", {"at": "92%"}), ("pose", "kid", "idle", {"at": "92%"}))
    s.nar("They were very poor, and they had no food at all.", ("pose", "mama", "sad", {"at": 0.3}), ("pose", "kid", "sad", {"at": 0.3}))
    s.nar("Their tummies went rumble, rumble, rumble!", ("sfx", "rumble", {"at": "38%", "gain": 0.9}), ("sfx", "rumble", {"at": "66%", "gain": 0.9}), tail=0.7)
    s.say("mama", "Oh dear! We have nothing to eat.", ("pose", "mama", "sad"))
    s.say("kid", "Do not worry, Mama! I will go and find some food.", ("pose", "kid", "cheer", {"at": "45%"}), ("pose", "kid", "idle", {"at": "95%"}), ("pose", "mama", "happy", {"at": "60%"}))
    s.nar("So the little girl went off into the big, green forest.", ("walk", "kid", 1500, 652, {"at": 0.3, "speed": 160, "pose": "walk"}), ("pose", "mama", "wave", {"at": 0.6}))

    # ---------------------------------------------------------------- 2 the kind old woman gives her a magic pot
    s = t.scene("The big, green forest", "forest", mood="calm", title="The kind old woman")
    s.actor("kid", "girl", -160, 652, 0.95, face=1, **KID)
    s.actor("old", "girl", 940, 650, 0.95, face=-1, **OLD_P)
    s.nar("She walked and walked, deep into the forest.", ("walk", "kid", 400, 652, {"fit": True}))
    s.nar("There, she met a kind old woman.", ("pose", "old", "wave", {"at": 0.3}), ("fx", "sparkle", 940, 420, {"at": 0.4, "dur": 2.0, "r": 150}), ("pose", "old", "idle", {"at": "95%"}))
    s.say("old", "Hello, little girl! Why do you look so sad?", ("pose", "old", "happy", {"at": "60%"}))
    s.say("kid", "My mama and I are very hungry, and we have no food.", ("pose", "kid", "sad"))
    s.say("old", "Do not worry, dear. I have a special gift for you.", ("pose", "old", "happy", {"at": "25%"}), ("hold", "old", "pot", {"at": "68%"}),
          ("fx", "sparkle", 880, 470, {"at": "68%", "dur": 2.2, "r": 130}), ("sfx", "pop", {"at": "68%"}))
    s.nar("It was a little black pot, with a golden star.", ("cam", 760, 410, 1.4, {"dur": 1.6}), ("pose", "kid", "surprised", {"at": 0.4}))
    s.say("old", "It is a magic pot! When you say, Cook, little pot, cook, it makes yummy porridge.", ("pose", "old", "happy"), ("pose", "kid", "happy", {"at": "50%"}))
    s.say("old", "And when you say, Stop, little pot, stop, it stops.", ("pose", "old", "talk"))
    s.say("old", "Say it with me! " + MG_GO, ("pose", "old", "cheer", {"at": "50%"}), ("pose", "old", "happy", {"at": "95%"}), ("fx", "sparkle", 880, 470, {"at": "88%", "dur": 2.0, "r": 120}))
    s.wait(1.9, ("pose", "kid", "cheer", {"at": 0.2}), ("pose", "kid", "happy", {"at": 1.4}))
    s.say("old", "Now say, " + MG_STOP, ("pose", "old", "cheer", {"at": "50%"}), ("pose", "old", "happy", {"at": "95%"}))
    s.wait(1.9, ("pose", "kid", "cheer", {"at": 0.2}), ("pose", "kid", "happy", {"at": 1.4}))
    s.say("kid", "I will never forget the magic words!", ("pose", "kid", "cheer"), ("hop", "kid", {"at": "40%"}))
    s.say("old", "Wonderful! Now take the pot home to your mama.", ("walk", "kid", 770, 652, {"at": 0.2, "speed": 170}), ("hold", "old", None, {"at": "62%"}),
          ("hold", "kid", "pot", {"at": "62%"}), ("sfx", "pop", {"at": "62%"}), ("pose", "old", "happy"))
    s.nar("The girl said thank you, and ran all the way home with her magic pot.", ("cam", 640, 360, 1.0, {"dur": 1.4}), ("walk", "kid", -220, 652, {"at": 0.3, "speed": 330, "pose": "run"}),
          ("pose", "old", "wave", {"at": 0.5}))

    # ---------------------------------------------------------------- 3 the pot cooks porridge for dinner
    s = t.scene("Home again", "room", mood="happy", title="Magic porridge")
    s.prop("pot", "mpot", MP_X, MP_Y, MP_K, show=False, fill=0.0)
    s.actor("mama", "girl", 380, 652, 0.95, face=1, **MAMA_P)
    s.actor("kid", "girl", 1500, 652, 0.95, face=-1, hold="pot", **KID)
    s.nar("The little girl ran home, and showed the pot to her mother.", ("walk", "kid", 900, 652, {"fit": True}), ("pose", "mama", "surprised", {"at": "80%"}))
    s.say("mama", "A little pot? But what can it do?", ("pose", "mama", "think"))
    s.say("kid", "Watch, Mama! It is a magic pot!", ("pose", "kid", "happy"), ("hold", "kid", None, {"at": "55%"}), ("show", "pot", {"at": "55%"}),
          ("fx", "sparkle", MP_X, MP_Y - 90, {"at": "55%", "dur": 2.0, "r": 150}))
    s.say("kid", MG_GO, ("pose", "kid", "cheer", {"at": "40%"}), *_mp_start(), tail=0.6)
    s.nar("Bubble, bubble, bubble! The little pot began to cook.", ("set", "pot", "fill", 1.0, {"at": 0.4, "dur": 3.0}), ("sfx", "blub", {"at": 0.3, "gain": 0.8}),
          ("sfx", "blub", {"at": 1.8, "gain": 0.8}), ("pose", "mama", "surprised", {"at": 0.4}), ("pose", "kid", "happy", {"at": 0.4}), tail=0.5)
    s.say("mama", "Look! The pot is full of warm, sweet porridge!", ("pose", "mama", "happy"), ("hop", "mama", {"at": "50%"}))
    s.say("kid", MG_STOP, ("pose", "kid", "happy", {"at": "20%"}), ("set", "pot", "shake", 0.0, {"at": "92%", "dur": 0.3}), ("set", "pot", "glow", 0.0, {"at": "92%", "dur": 0.9}),
          ("sfx", "ding", {"at": "95%"}))
    s.nar("And the little pot stopped. Mama and the little girl ate the porridge, and it was so yummy!", ("hold", "mama", "bowl", {"at": 0.3}), ("hold", "kid", "bowl", {"at": 0.3}),
          ("pose", "mama", "eat", {"at": 0.5}), ("pose", "kid", "eat", {"at": 0.5}), ("sfx", "munch", {"at": "60%", "gain": 0.6}), ("sfx", "munch", {"at": "78%", "gain": 0.6}),
          ("sfx", "gulp", {"at": "93%", "gain": 0.6}))
    s.say("mama", "Mmm, mmm, mmm! It is the best porridge in the world!", ("pose", "mama", "eat"), ("pose", "kid", "eat"))
    s.nar("From that day on, they were never hungry again.", ("pose", "mama", "happy"), ("pose", "kid", "happy"), ("hold", "mama", None, {"at": "70%"}), ("hold", "kid", None, {"at": "70%"}),
          ("fx", "hearts", "mama", 0, {"at": 0.4, "dur": 3.5}), ("fx", "hearts", "kid", 0, {"at": 0.6, "dur": 3.5}))

    # ---------------------------------------------------------------- 4 Mama forgets the magic words
    s = t.scene("Home alone", "room", mood="tense", title="Oh no, Mama!")
    s.prop("pot", "mpot", MP_X, MP_Y, MP_K, fill=0.0)
    s.prop("fl", "porridge", 640, 700, 1.0, h=0.0, l=600, r=680)
    s.actor("mama", "girl", 400, 652, 0.95, face=1, **MAMA_P)
    s.actor("kid", "girl", 880, 652, 0.95, face=-1, **KID)
    s.nar("One sunny day, the little girl went out to play.", ("pose", "kid", "wave", {"at": 0.3}), ("walk", "kid", 1500, 652, {"at": "45%", "speed": 190, "pose": "walk"}),
          ("pose", "mama", "wave", {"at": 0.4}))
    s.nar("Mama stayed at home, and her tummy went rumble, rumble, rumble!", ("pose", "mama", "sad", {"at": 0.3}), ("sfx", "rumble", {"at": "50%", "gain": 0.9}),
          ("sfx", "rumble", {"at": "78%", "gain": 0.9}))
    s.say("mama", "I am so hungry! I will make some porridge with the magic pot.", ("walk", "mama", 440, 652, {"at": 0.2, "speed": 100}), ("pose", "mama", "happy", {"at": "20%"}))
    s.say("mama", MG_GO, ("pose", "mama", "cheer", {"at": "30%"}), *_mp_start(), tail=0.6)
    s.nar("Bubble, bubble, bubble! The pot filled up with porridge.", ("set", "pot", "fill", 1.0, {"at": 0.4, "dur": 2.4}), ("sfx", "blub", {"at": 0.3, "gain": 0.8}),
          ("sfx", "blub", {"at": 1.7, "gain": 0.8}), ("pose", "mama", "happy", {"at": 0.4}), tail=0.4)
    s.say("mama", "That is enough porridge for me. Now, how do I stop it?", ("pose", "mama", "think", {"at": "30%"}), ("set", "pot", "over", 0.35, {"at": 0.2, "dur": 2.4}))
    s.nar("Oh no! Mama had forgotten the magic words!", ("pose", "mama", "surprised", {"at": 0.3}), ("fx", "mark", "mama", -95, {"at": 0.5, "dur": 3.0, "text": "?"}),
          ("set", "pot", "over", 0.6, {"at": 0.2, "dur": 2.0}))
    s.say("mama", "Hush, little pot, hush!", ("pose", "mama", "scared", {"at": "30%"}), ("set", "pot", "over", 0.85, {"at": "50%", "dur": 1.4}), *_mp_flood(0.12, 520, 760, at="55%", dur=1.4))
    s.say("mama", "Quiet, little pot, quiet!", ("pose", "mama", "scared"), *_mp_flood(0.2, 400, 880, at="55%", dur=1.4), ("sfx", "blub", {"at": "70%", "gain": 0.8}))
    s.say("mama", "Enough, little pot, enough!", ("pose", "mama", "scared"), ("hop", "mama", {"at": "70%"}), *_mp_flood(0.3, 230, 1050, at="55%", dur=1.4),
          ("sfx", "blub", {"at": "70%", "gain": 0.8}))
    s.nar("Do you remember the magic words? Say them out loud to help Mama!", ("pose", "mama", "scared"), *_mp_flood(0.34, 120, 1160, at=0.2, dur=3.0), ("fx", "mark", "mama", -95, {"at": 1.0, "dur": 4.0, "text": "?"}))
    s.wait(2.4, ("pose", "mama", "scared"), *_mp_flood(0.38, -80, 1360, at=0.0, dur=2.4), ("sfx", "blub", {"at": 0.5, "gain": 0.8}))
    s.say("mama", "Oh no! The porridge is coming out of the pot!", ("pose", "mama", "scared"), ("hop", "mama", {"at": "50%"}), *_mp_flood(0.42, at="30%", dur=2.0))
    s.nar("It poured over the floor, and out of the door, and into the street!", ("sfx", "blub", {"at": 0.4, "gain": 0.8}), ("sfx", "whoosh", {"at": "70%", "gain": 0.6}),
          *_mp_flood(0.46, at=0.2, dur=3.0), tail=0.6)

    # ---------------------------------------------------------------- 5 porridge in the whole village
    s = t.scene("The village", "meadow", mood="chase", title="Porridge everywhere!")
    for i, (cx, wall, roof) in enumerate(MP_HOUSES):
        s.prop("h%d" % i, "cottage", cx, 606, 0.8, wall=wall, roof=roof, door=0.0)
    s.prop("fl", "porridge", 640, 700, 1.0, h=0.12, l=-80, r=300)
    s.actor("gpa", "girl", 560, 652, 0.95, face=-1, **OLD_M)
    s.actor("gma", "girl", 790, 652, 0.95, face=1, **OLD_W)
    s.actor("nei", "girl", 1000, 652, 0.9, face=-1, **GOLD)
    s.nar("Porridge poured out of Mama's house, and ran down the street.", ("set", "h0", "door", 1.0, {"at": 0.3, "dur": 0.6}), *_mp_flood(0.26, -80, 520, at=0.6, dur=3.0),
          ("pose", "gpa", "surprised", {"at": 1.8}), ("pose", "gma", "surprised", {"at": 2.2}))
    s.nar("Soon, there was porridge all around Mama's house. One house!", ("fx", "mark", 190, 330, {"at": 0.4, "dur": 60.0, "text": "1"}), *_mp_flood(0.34, -80, 640, at=0.4, dur=2.6),
          ("pose", "nei", "surprised", {"at": 1.0}))
    s.nar("Then, there was porridge all around the next house. Two houses!", ("fx", "mark", 640, 330, {"at": 0.5, "dur": 60.0, "text": "2"}), *_mp_flood(0.44, -80, 940, at=0.4, dur=2.6),
          ("pose", "gpa", "scared", {"at": 1.0}), ("pose", "gma", "scared", {"at": 1.4}))
    s.nar("And then, there was porridge all around the last house. Three houses!", ("fx", "mark", 1090, 330, {"at": 0.6, "dur": 60.0, "text": "3"}), *_mp_flood(0.54, -80, 1360, at=0.4, dur=2.6),
          ("pose", "nei", "scared", {"at": 1.2}))
    s.say("gpa", "Goodness gracious! Where is all this porridge coming from?", ("pose", "gpa", "surprised"), ("hop", "gpa", {"at": "30%"}))
    s.say("gma", "Oh my! The porridge is up to my tummy!", ("pose", "gma", "scared"), *_mp_flood(0.64, at="40%", dur=2.0))
    s.say("nei", "Yum! It smells so sweet!", ("pose", "nei", "eat"), ("sfx", "munch", {"at": "60%", "gain": 0.5}))
    s.nar("Porridge in the garden! Porridge on the road! Porridge, porridge, everywhere!", ("pose", "gpa", "scared"), ("pose", "gma", "scared"), ("pose", "nei", "happy"),
          *_mp_flood(0.7, at=0.4, dur=3.0), ("sfx", "blub", {"at": 0.6, "gain": 0.8}), ("sfx", "blub", {"at": 2.6, "gain": 0.8}))
    s.say("gpa", "Somebody, please find the little girl!", ("pose", "gpa", "surprised"), ("hop", "gpa", {"at": "50%"}))
    s.nar("But where was the little girl?", ("fx", "mark", "gpa", -95, {"at": 0.5, "dur": 3.0, "text": "?"}), ("fx", "mark", "gma", -95, {"at": 0.7, "dur": 3.0, "text": "?"}),
          ("fx", "mark", "nei", -95, {"at": 0.9, "dur": 3.0, "text": "?"}), tail=0.6)

    # ---------------------------------------------------------------- 6 the girl comes home and says the magic words
    s = t.scene("Stop, little pot!", "room", mood="tense", title="Stop, little pot!")
    s.prop("pot", "mpot", MP_X, MP_Y, MP_K, fill=1.0, over=1.0, shake=1.0, glow=0.6)
    s.prop("fl", "porridge", 640, 700, 1.0, h=0.46, l=-80, r=1360)
    s.actor("mama", "girl", 900, 652, 0.95, face=-1, **MAMA_P)
    s.actor("kid", "girl", -160, 652, 0.95, face=1, **KID)
    s.nar("Just then, the little girl came running home.", ("walk", "kid", 380, 652, {"fit": True, "pose": "run"}), ("pose", "mama", "scared"))
    s.say("kid", "Mama! What happened?", ("pose", "kid", "surprised"))
    s.say("mama", "I forgot the magic words, and the pot will not stop!", ("pose", "mama", "sad"))
    s.say("kid", "Do not worry, Mama. I remember the magic words!", ("pose", "kid", "cheer", {"at": "40%"}), ("hop", "kid", {"at": "45%"}))
    s.nar("Can you say them with her? Let us say them together!", ("pose", "kid", "happy"), ("pose", "mama", "think"))
    s.say("kid", MG_STOP, ("pose", "kid", "cheer", {"at": "30%"}), ("set", "pot", "shake", 0.0, {"at": "92%", "dur": 0.3}), ("set", "pot", "glow", 0.0, {"at": "92%", "dur": 1.0}),
          ("set", "pot", "over", 0.0, {"at": "92%", "dur": 1.8}), ("fx", "sparkle", MP_X, MP_Y - 100, {"at": "92%", "dur": 2.4, "r": 190}), ("sfx", "ding", {"at": "95%"}), tail=0.7)
    s.nar("And the little pot stopped. No more porridge! Hooray!", ("pose", "kid", "cheer", {"at": 0.2}), ("pose", "mama", "cheer", {"at": 0.4}), ("hop", "kid", {"at": 0.8}),
          ("hop", "mama", {"at": 1.1}), ("fx", "hearts", "kid", 0, {"at": 0.6, "dur": 3.5}), ("fx", "hearts", "mama", 0, {"at": 0.9, "dur": 3.5}))
    s.say("mama", "Thank you, my clever girl! I will never forget the magic words again.", ("pose", "mama", "happy"), ("pose", "kid", "happy"))
    s.nar("But what about all that porridge?", ("pose", "mama", "think"), ("pose", "kid", "think"), ("fx", "mark", "kid", -95, {"at": 0.5, "dur": 3.0, "text": "?"}))
    s.say("kid", "Let us share it with our friends!", ("pose", "kid", "cheer"), ("hop", "kid", {"at": "50%"}), ("pose", "mama", "happy"))

    # ---------------------------------------------------------------- 7 a porridge party for the whole village
    s = t.scene("Porridge party", "meadow", mood="triumph", title="Porridge party")
    for i, (cx, wall, roof) in enumerate(MP_HOUSES):
        s.prop("h%d" % i, "cottage", cx, 606, 0.8, wall=wall, roof=roof, door=1.0 if i == 0 else 0.0, smoke=False)
    s.prop("fl", "porridge", 640, 700, 1.0, h=0.5, l=-80, r=1360)
    for gid, gx, _who in MP_PARTY:
        s.prop("b_" + gid, "veg", gx, 252, 1.0, kind="bowl", rest=1.0, pop=0.0, size=1.0)
    s.actor("kid", "girl", 300, 652, 0.95, face=1, hold="pot", **KID)
    s.actor("mama", "girl", 470, 652, 0.95, face=1, **MAMA_P)
    s.actor("gpa", "girl", 1500, 652, 0.95, face=-1, **OLD_M)
    s.actor("gma", "girl", 1500, 652, 0.95, face=-1, **OLD_W)
    s.actor("nei", "girl", 1500, 652, 0.9, face=-1, **GOLD)
    s.nar("The little girl and her mama called all their neighbors.", ("pose", "kid", "wave", {"at": 0.3}), ("pose", "mama", "wave", {"at": 0.3}),
          ("walk", "gpa", 830, 652, {"at": 0.6, "speed": 230, "pose": "walk"}), ("walk", "gma", 985, 652, {"at": 0.9, "speed": 230, "pose": "walk"}),
          ("walk", "nei", 1135, 652, {"at": 1.2, "speed": 230, "pose": "walk"}), tail=0.6)
    s.say("gpa", "A porridge party? What a wonderful idea!", ("pose", "gpa", "cheer"), ("pose", "gma", "happy"), ("pose", "nei", "happy"))
    s.say("gma", "I will bring bowls and spoons for everybody!", ("pose", "gma", "cheer", {"at": "30%"}), ("hop", "gma", {"at": "40%"}))
    s.nar("Everyone ate, and ate, and ate. Yum, yum, yum!", *[("hold", g[0], "bowl", {"at": 0.3}) for g in MP_PARTY], *[("pose", g[0], "eat", {"at": 0.5}) for g in MP_PARTY],
          *_mp_flood(0.22, at=0.4, dur=3.4), ("sfx", "munch", {"at": "30%", "gain": 0.6}), ("sfx", "munch", {"at": "55%", "gain": 0.6}), ("sfx", "gulp", {"at": "88%", "gain": 0.6}),
          ("fx", "hearts", "gma", 0, {"at": 0.8, "dur": 3.5}))
    s.say("nei", "Mmm, mmm, mmm! The porridge is so sweet!", *[("pose", g[0], "eat") for g in MP_PARTY], ("hop", "nei", {"at": "60%"}))
    s.nar("Soon, all the porridge was gone.", *[("pose", g[0], "happy") for g in MP_PARTY], *_mp_flood(0.0, at=0.2, dur=2.6), ("fx", "sparkle", 640, 560, {"at": 0.6, "dur": 2.6, "r": 300}))
    s.nar("Let us count the bowls of porridge!", ("fx", "sparkle", 640, 250, {"at": 0.3, "dur": 3.0, "r": 360}))
    for i, (gid, gx, who) in enumerate(MP_PARTY):
        s.nar("%s! A bowl for %s." % (["One", "Two", "Three", "Four", "Five"][i], who), ("set", "b_" + gid, "pop", 1.0, {"at": 0.05, "dur": 0.4}),
              ("fx", "mark", gx, 150, {"at": 0.05, "dur": 60.0, "text": str(i + 1)}), ("pose", gid, "cheer", {"at": 0.1}), ("pose", gid, "happy", {"at": "92%"}), tail=0.3)
    s.nar("Five bowls of porridge, and five happy friends!", *[("hop", g[0], {"at": "%d%%" % (15 + 12 * j)}) for j, g in enumerate(MP_PARTY)], *[("pose", g[0], "cheer") for g in MP_PARTY],
          ("fx", "sparkle", 640, 330, {"at": 0.2, "dur": 3.0, "r": 380}), ("fx", "confetti", 0, 0, {"at": 0.4, "dur": 60.0}), tail=0.8)

    _outro(t, "Remember, little ones: always listen carefully, and share with your neighbors.", caption="Listen well, and share!")
    return t


# ================================================================================================ cinderella
CIN_RAGS = dict(dress="#A7A7B8", hair="#F2B33D")                                          # Cinderella in her old grey dress
CIN_GOWN = dict(gown="#5FD8C2", hair="#F2B33D", hat_kind="crown")                         # ... and in her sparkly ball gown, with glass slippers
STEP_MA = dict(gown="#8E3B8A", hair="#2B2330", shoe="#5A2A57")                            # the stepmother
STEP_1 = dict(gown="#FF9A3D", hair="#C8452B", shoe="#E2574C", hat_kind="bow", hat_color="#FF5C8A")      # the first stepsister
STEP_2 = dict(gown="#8FD14F", hair="#3B2A22", shoe="#3E7A2A", hat_kind="bow", hat_color="#FFD21F")      # the second stepsister
FAIRY = dict(dress="#B58CFF", hair="#EFE6FF", granny="#E6D3FF", wings="#BDEBFF")           # the fairy godmother
PRINCE = dict(prince="#3E7BE0", hair="#6B3A1E", hat_kind="crown")
CK_X, CK_Y, CK_K = 1170, 650, 0.78                                                        # the big clock of the ballroom
CIN_HOUSES = ((220, "#FFE9E0", "#7B5EA7"), (640, "#FFF1D0", "#5FA8D3"), (1060, "#EAF4FF", "#D9654F"))
NUMBERS = ["One", "Two", "Three", "Four", "Five", "Six", "Seven", "Eight", "Nine", "Ten", "Eleven", "Twelve"]


def _swap(old, new, at, y=70):
    """Cinderella changes her clothes behind a magic flash: the old actor goes away, the new one pops up in the very same place."""
    return [("fx", "poof", old, y, {"at": at, "dur": 1.1, "sfx": "tada"}), ("hide", old, {"at": at + 0.3}), ("show", new, {"at": at + 0.3})]


def _hooves(n, at=0.0, gap=0.3):
    return [("sfx", "hoof" if i % 2 else "hoof2", {"at": at + i * gap, "gain": 0.55}) for i in range(n)]


def cinderella(lang="en"):
    t = Tale("tale-cinderella", "Cinderella | Fairy Tale Story for Kids | Bibi Buzz TV",
             "Cinderella is a kind girl who works hard for her stepmother and her two stepsisters. When the prince invites everybody to a royal ball, her fairy godmother "
             "turns a pumpkin into a golden carriage, and gives her a sparkly gown and glass slippers. But the magic ends at midnight! Count the twelve strikes of the big "
             "clock, and see who can wear the glass slipper. Watch the classic fairy tale about kindness and courage, in a gentle, colorful animated story in simple "
             "English for toddlers and preschoolers.",
             TAGS + ["cinderella", "cinderella story", "cinderella fairy tale", "glass slipper", "fairy godmother", "princess story", "counting story", "kindness story"],
             {"nar": NAR, "cin": (ANA, "+0%", "+10Hz"), "cing": (ANA, "+0%", "+10Hz"), "sm": (ARIA, "-8%", "-14Hz"), "s1": (ANA, "+12%", "+34Hz"),
              "s2": (ANA, "-2%", "+2Hz"), "fg": (ARIA, "-12%", "+4Hz"), "pr": (GUY, "-2%", "+0Hz")}, lang=lang)
    t.bubble_tint = {"cin": "#E3F4FF", "cing": "#DDF7F1", "sm": "#EBDDFF", "s1": "#FFE9D2", "s2": "#E4F5D8", "fg": "#F1E6FF", "pr": "#DDEBFF"}
    t.cover = dict(bg="castle_night", title=("CINDERELLA",), size=124, gap=124,
                   props=[("coach", "carriage", 250, 706, 1.3, dict(morph=1.0, glow=1.0))],
                   actors=[("cin", "girl", 620, 712, 1.55, 1, "curtsy", dict(CIN_GOWN)), ("pr", "girl", 930, 712, 1.45, -1, "happy", dict(PRINCE)),
                           ("fg", "girl", 1140, 700, 1.15, -1, "wave", dict(FAIRY, hold="wand"))])
    _intro(t, ("CINDERELLA",), "Today's story is... Cinderella!")

    # ---------------------------------------------------------------- 1 a kind girl and her unkind family (counting 1-4)
    s = t.scene("Cinderella's house", "room", mood="calm", title="A kind girl")
    s.prop("fp", "fireplace", 140, 640, 0.85)
    s.actor("cin", "girl", 370, 652, 0.95, face=1, hold="broom", **CIN_RAGS)
    s.actor("sm", "girl", 1500, 652, 0.95, face=-1, **STEP_MA)
    s.actor("s1", "girl", 1700, 652, 0.95, face=-1, **STEP_1)
    s.actor("s2", "girl", 1900, 652, 0.95, face=-1, **STEP_2)
    s.nar("Once upon a time, there was a kind girl named Cinderella.", ("pose", "cin", "sweep", {"at": 0.2}), ("fx", "sparkle", "cin", 0, {"at": 0.6, "dur": 3.0, "r": 110}))
    s.nar("She lived with her stepmother and her two stepsisters.", ("pose", "cin", "sweep"), ("walk", "sm", 610, 652, {"at": 0.3, "speed": 260}),
          ("walk", "s1", 850, 652, {"at": 0.6, "speed": 300}), ("walk", "s2", 1090, 652, {"at": 0.9, "speed": 330}))
    s.nar("Let us count them!", ("pose", "cin", "sweep"), ("fx", "sparkle", 640, 400, {"at": 0.2, "dur": 2.5, "r": 330}), tail=0.3)
    s.nar("One! Cinderella, the kind girl.", ("hop", "cin", {"at": 0.3}), ("fx", "mark", "cin", -95, {"at": 0.35, "dur": 11.0, "text": "1"}))
    s.nar("Two! Her stepmother.", ("hop", "sm", {"at": 0.3}), ("fx", "mark", "sm", -95, {"at": 0.35, "dur": 8.4, "text": "2"}))
    s.nar("Three! The first stepsister.", ("hop", "s1", {"at": 0.3}), ("fx", "mark", "s1", -95, {"at": 0.35, "dur": 5.7, "text": "3"}))
    s.nar("Four! The second stepsister.", ("hop", "s2", {"at": 0.3}), ("fx", "mark", "s2", -95, {"at": 0.35, "dur": 3.0, "text": "4"}), tail=0.5)
    s.nar("But the stepmother and the stepsisters were not kind.", ("pose", "sm", "proud"), ("pose", "s1", "proud"), ("pose", "s2", "proud"), ("pose", "cin", "sad", {"at": 0.4}))
    s.say("sm", "Cinderella! Sweep the floor, and wash the dishes!", ("pose", "sm", "proud"), ("pose", "cin", "sad"))
    s.say("s1", "And make my bed!", ("pose", "s1", "proud"))
    s.say("s2", "And polish my shoes!", ("pose", "s2", "proud"))
    s.say("cin", "Yes, stepmother. I will do it right away!", ("pose", "cin", "sweep"), ("pose", "sm", "proud"))
    s.nar("Cinderella worked hard all day long, and she never stopped smiling.", ("pose", "cin", "sweep"), ("fx", "sparkle", "cin", 0, {"at": 0.5, "dur": 3.5, "r": 120}),
          ("fx", "hearts", "cin", 0, {"at": 1.0, "dur": 3.5}))

    # ---------------------------------------------------------------- 2 the invitation to the royal ball
    s = t.scene("The invitation", "room", mood="happy", title="The royal ball")
    s.prop("fp", "fireplace", 140, 640, 0.85)
    s.actor("cin", "girl", 370, 652, 0.95, face=1, hold="broom", **CIN_RAGS)
    s.actor("sm", "girl", 610, 652, 0.95, face=-1, hold="scroll", **STEP_MA)
    s.actor("s1", "girl", 850, 652, 0.95, face=-1, **STEP_1)
    s.actor("s2", "girl", 1090, 652, 0.95, face=-1, **STEP_2)
    s.nar("One day, a letter came from the castle.", ("pose", "cin", "sweep"), ("pose", "sm", "wave", {"at": 0.4}), ("fx", "sparkle", "sm", 0, {"at": 0.5, "dur": 3.0, "r": 120}))
    s.say("sm", "Girls! The prince is having a royal ball!", ("pose", "sm", "cheer"), ("pose", "s1", "surprised", {"at": "50%"}), ("pose", "s2", "surprised", {"at": "50%"}))
    s.say("s1", "A ball? I will wear my prettiest dress!", ("pose", "s1", "cheer"), ("hop", "s1", {"at": "60%"}), ("pose", "sm", "happy"))
    s.say("s2", "And I will dance with the prince!", ("pose", "s2", "cheer"), ("hop", "s2", {"at": "60%"}), ("pose", "s1", "happy"))
    s.say("cin", "May I go to the ball, too?", ("pose", "cin", "happy"), ("walk", "cin", 450, 652, {"at": 0.2, "speed": 100, "pose": "walk"}), ("pose", "s1", "idle"), ("pose", "s2", "idle"))
    s.say("sm", "You? No, Cinderella! You have too much work to do.", ("pose", "sm", "proud"), ("pose", "cin", "sad", {"at": "30%"}), ("pose", "s1", "laugh"), ("pose", "s2", "laugh"))
    s.nar("The stepsisters put on their fancy dresses, and off they went to the ball.", ("pose", "s1", "cheer"), ("pose", "s2", "cheer"), ("pose", "sm", "proud"),
          ("walk", "s1", 1500, 652, {"at": 0.6, "speed": 190}), ("walk", "s2", 1650, 652, {"at": 0.9, "speed": 190}), ("walk", "sm", 1800, 652, {"at": 1.2, "speed": 190}))
    s.nar("Cinderella was left all alone, and she began to cry.", ("pose", "cin", "sad"), ("hold", "cin", None, {"at": 0.4}), tail=0.7)

    # ---------------------------------------------------------------- 3 the fairy godmother and her magic
    s = t.scene("The garden", "garden_night", mood="night", title="The fairy godmother")
    s.prop("coach", "carriage", 960, 664, 1.0, morph=0.0)
    s.actor("cin", "girl", -160, 652, 0.95, face=1, **CIN_RAGS)
    s.actor("cing", "girl", 340, 652, 0.95, face=1, show=False, **CIN_GOWN)
    s.actor("fg", "girl", 640, 640, 0.95, face=-1, show=False, **FAIRY)
    s.nar("Cinderella ran out into the garden, and she cried and cried.", ("walk", "cin", 340, 652, {"fit": True, "pose": "run"}), ("pose", "cin", "sad", {"at": -0.05}))
    s.nar("Then, suddenly, there was a bright light!", ("fx", "poof", 640, 520, {"at": 0.7, "dur": 1.1, "sfx": "sparkle"}), ("show", "fg", {"at": 1.0}), ("pose", "fg", "wave", {"at": 1.0}),
          ("pose", "cin", "surprised", {"at": 1.0}), ("fx", "mark", "cin", -95, {"at": 1.2, "dur": 2.0, "text": "!"}))
    s.nar("It was her fairy godmother!", ("pose", "fg", "happy"), ("fx", "sparkle", "fg", 0, {"at": 0.3, "dur": 3.0, "r": 140}))
    s.say("fg", "Do not cry, Cinderella! You will go to the ball!", ("pose", "fg", "cheer", {"at": "50%"}), ("pose", "cin", "surprised"))
    s.say("cin", "But I have no dress, and no carriage!", ("pose", "cin", "sad"), ("pose", "fg", "idle"))
    s.say("fg", "Do not worry, my dear. I have some magic for you!", ("pose", "fg", "happy"), ("hold", "fg", "wand", {"at": "55%"}), ("fx", "sparkle", "fg", -20, {"at": "60%", "dur": 2.5, "r": 150}))
    s.nar("She pointed her wand at the big, orange pumpkin.", ("cam", 800, 440, 1.25, {"at": 0.3, "dur": 1.4}), ("pose", "fg", "cheer", {"at": 0.8}),
          ("set", "coach", "glow", 1.0, {"at": 1.0, "dur": 0.6}), ("set", "coach", "shake", 1.0, {"at": 1.2, "dur": 0.4}), ("fx", "sparkle", 960, 540, {"at": 0.9, "dur": 3.0, "r": 150}))
    s.nar("Sparkle, sparkle, sparkle! The pumpkin turned into a golden carriage!", ("fx", "sparkle", 960, 480, {"at": 0.2, "dur": 5.0, "r": 230}), ("fx", "poof", 960, 520, {"at": 1.7, "dur": 1.1, "r": 270, "sfx": "tada"}),
          ("set", "coach", "morph", 1.0, {"at": 2.0, "dur": 0.15}), ("set", "coach", "shake", 0.0, {"at": 2.4, "dur": 0.4}), ("cam", 640, 360, 1.0, {"at": 3.6, "dur": 1.2}), tail=0.6)
    s.nar("Then she waved her wand again. Cinderella's old dress turned into a beautiful, sparkly gown, with glass slippers!", ("pose", "fg", "cheer", {"at": 0.5}), *_swap("cin", "cing", 2.2),
          ("pose", "cing", "surprised", {"at": 2.6}), ("pose", "fg", "happy", {"at": 3.4}), ("fx", "sparkle", "cing", 0, {"at": 2.6, "dur": 5.0, "r": 150}), tail=0.6)
    s.say("cing", "Oh, thank you! It is so beautiful!", ("pose", "cing", "cheer"), ("hop", "cing", {"at": "55%"}))
    s.say("fg", "But remember, the magic will end at midnight. You must be home before the clock strikes twelve!", ("pose", "fg", "talk"), ("fx", "mark", "fg", -95, {"at": "75%", "dur": 3.0, "text": "12"}),
          ("pose", "cing", "surprised", {"at": "60%"}))
    s.say("cing", "I will remember! Thank you, fairy godmother!", ("pose", "cing", "cheer"), ("hop", "cing", {"at": "55%"}), ("pose", "fg", "wave", {"at": "50%"}))
    s.nar("Cinderella climbed into the golden carriage, and off she went to the castle.", ("pose", "fg", "wave", {"at": 0.2}), ("fx", "poof", "fg", 65, {"at": 0.9, "dur": 1.1, "r": 210, "sfx": "sparkle"}),
          ("hide", "fg", {"at": 1.2}), ("walk", "cing", 820, 664, {"at": 0.4, "speed": 170}), ("hide", "cing", {"at": 3.4}),
          ("set", "coach", "dx", 700, {"at": 3.7, "dur": 3.3}), *_hooves(10, at=3.8, gap=0.33), ("fx", "sparkle", 1010, 480, {"at": 3.7, "dur": 3.5, "r": 260}), tail=0.5)

    # ---------------------------------------------------------------- 4 dancing at the ball
    s = t.scene("The ballroom", "ballroom", mood="happy", title="Dancing at the ball")
    s.prop("ck", "clock", CK_X, CK_Y, CK_K, h=11.0, mn=52.0)
    s.actor("sm", "girl", 110, 668, 0.95, face=1, **STEP_MA)
    s.actor("s1", "girl", 255, 672, 0.95, face=1, **STEP_1)
    s.actor("s2", "girl", 400, 668, 0.95, face=1, **STEP_2)
    s.actor("cing", "girl", 1500, 676, 0.95, face=-1, **CIN_GOWN)
    s.actor("pr", "girl", 1500, 676, 0.95, face=-1, **PRINCE)
    s.nar("At the castle, the royal ball had begun.", ("walk", "cing", 570, 676, {"speed": 215, "pose": "walk"}), ("fx", "sparkle", 640, 330, {"at": 0.5, "dur": 4.0, "r": 380}))
    s.nar("Everybody looked at the beautiful girl in the sparkly gown.", ("pose", "sm", "surprised"), ("pose", "s1", "surprised"), ("pose", "s2", "surprised"), ("pose", "cing", "happy"))
    s.nar("Even her stepsisters did not know who she was!", ("fx", "mark", "sm", -95, {"at": 0.5, "dur": 3.0, "text": "?"}), ("fx", "mark", "s1", -95, {"at": 0.8, "dur": 3.0, "text": "?"}),
          ("fx", "mark", "s2", -95, {"at": 1.1, "dur": 3.0, "text": "?"}), tail=0.5)
    s.nar("The prince walked up to her, and bowed.", ("walk", "pr", 750, 676, {"fit": True}), ("face", "cing", 1, {"at": 0.3}), ("pose", "pr", "happy", {"at": "70%"}), ("pose", "cing", "curtsy", {"at": "70%"}),
          ("pose", "sm", "idle"), ("pose", "s1", "idle"), ("pose", "s2", "idle"))
    s.say("pr", "Hello! May I have this dance?", ("pose", "pr", "happy"), ("pose", "cing", "curtsy"))
    s.say("cing", "Yes, please!", ("pose", "cing", "happy"), ("hop", "cing", {"at": "50%"}))
    s.nar("They danced, and danced, and danced.", ("pose", "cing", "dance", {"at": 0.4}), ("pose", "pr", "dance", {"at": 0.4}), ("fx", "hearts", "cing", 0, {"at": 0.8, "dur": 6.0}),
          ("fx", "sparkle", 660, 430, {"at": 0.4, "dur": 6.0, "r": 300}), tail=0.6)
    s.say("pr", "You are a wonderful dancer!", ("pose", "cing", "dance"), ("pose", "pr", "dance"))
    s.say("cing", "This is the best night of my life!", ("pose", "cing", "dance"), ("pose", "pr", "dance"), ("fx", "hearts", "pr", 0, {"at": "40%", "dur": 4.0}))
    s.nar("Cinderella was so happy that she forgot all about the time.", ("pose", "cing", "dance"), ("pose", "pr", "dance"), ("fx", "sparkle", 660, 430, {"at": 0.3, "dur": 4.0, "r": 300}), ("set", "ck", "mn", 54.0, {"at": 0.3, "dur": 3.2}), tail=0.5)

    # ---------------------------------------------------------------- 5 the clock strikes twelve (counting 1-12)
    s = t.scene("Midnight", "ballroom", mood="tense", title="Midnight!")
    s.prop("ck", "clock", CK_X, CK_Y, CK_K, h=11.0, mn=54.0)
    s.actor("cing", "girl", 570, 676, 0.95, face=1, **CIN_GOWN)
    s.actor("pr", "girl", 750, 676, 0.95, face=-1, **PRINCE)
    s.nar("But then, the big clock began to strike midnight!", ("pose", "cing", "dance"), ("pose", "pr", "dance"), ("cam", 800, 420, 1.2, {"at": 0.2, "dur": 1.6}),
          ("set", "ck", "mn", 60.0, {"at": 0.5, "dur": 1.6}), ("pose", "cing", "surprised", {"at": 1.3}), ("pose", "pr", "surprised", {"at": 1.3}),
          ("fx", "mark", "cing", -95, {"at": 1.5, "dur": 2.5, "text": "!"}))
    s.nar("Let us count the bongs!", ("fx", "sparkle", CK_X, 330, {"at": 0.2, "dur": 2.5, "r": 170}), tail=0.35)
    for i, word in enumerate(NUMBERS, 1):
        s.nar(word + "!", ("sfx", "bong", {"at": 0.0, "gain": 0.6}), ("set", "ck", "n", float(i), {"at": 0.0, "dur": 0.02}), ("set", "ck", "hit", 1.0, {"at": 0.0, "dur": 0.05}),
              ("set", "ck", "hit", 0.0, {"at": 0.3, "dur": 0.25}), ("fx", "mark", CK_X, 185, {"at": 0.05, "dur": 1.3, "text": str(i)}), tail=0.22 if i < 12 else 0.6)
    s.say("cing", "Oh no! It is midnight! I must go home!", ("pose", "cing", "scared"), ("hop", "cing", {"at": "55%"}), ("set", "ck", "n", 0.0, {"at": 0.3, "dur": 0.3}), ("pose", "pr", "surprised"))
    s.nar("Cinderella ran out of the ballroom as fast as she could!", ("cam", 640, 360, 1.0, {"at": 0.2, "dur": 1.2}), ("walk", "cing", -260, 690, {"at": 0.3, "speed": 430, "pose": "run"}),
          ("pose", "pr", "scared"), ("fx", "mark", "pr", -95, {"at": 1.0, "dur": 2.0, "text": "!"}))
    s.say("pr", "Wait! Please wait! Come back!", ("pose", "pr", "scared"), ("walk", "pr", 260, 690, {"at": 0.3, "speed": 230, "pose": "run"}), tail=0.5)

    # ---------------------------------------------------------------- 6 she loses a glass slipper on the castle steps
    s = t.scene("The castle steps", "castle_night", mood="sad", title="The glass slipper")
    s.prop("coach", "carriage", 230, 690, 0.85, morph=1.0)
    s.prop("sl", "slipper", 610, 604, 0.8, show=False)
    s.actor("cing", "girl", 640, 500, 0.95, face=-1, **CIN_GOWN)
    s.actor("cin", "girl", 520, 690, 0.95, face=-1, show=False, **CIN_RAGS)
    s.actor("pr", "girl", 660, 505, 0.95, face=-1, show=False, **PRINCE)
    s.nar("Cinderella ran down the castle steps, as fast as she could.", ("walk", "cing", 600, 600, {"fit": True, "pose": "run"}))
    s.nar("One of her glass slippers fell off, but she did not stop!", ("show", "sl", {"at": 0.4}), ("fx", "sparkle", 610, 560, {"at": 0.5, "dur": 6.0, "r": 120}),
          ("walk", "cing", 520, 690, {"at": 0.2, "speed": 300, "pose": "run"}), ("sfx", "ding", {"at": 0.4}))
    s.nar("Poof! The magic was over.", *_swap("cing", "cin", 0.4), ("fx", "poof", 230, 560, {"at": 0.4, "dur": 1.1, "r": 260}), ("set", "coach", "morph", 0.0, {"at": 0.7, "dur": 0.15}),
          ("pose", "cin", "sad", {"at": 0.9}), tail=0.5)
    s.nar("Her gown was an old dress again, and the golden carriage was a pumpkin.", ("pose", "cin", "sad"))
    s.nar("Cinderella ran all the way home.", ("pose", "cin", "sad", {"at": 0.0}), ("walk", "cin", -250, 690, {"at": 0.4, "speed": 330, "pose": "run"}), tail=0.3)
    s.nar("The prince ran after her, but she was gone.", ("show", "pr", {"at": 0.3}), ("walk", "pr", 640, 640, {"at": 0.5, "speed": 220, "pose": "run"}), ("pose", "pr", "surprised", {"at": 2.2}),
          ("fx", "mark", "pr", -95, {"at": 2.4, "dur": 2.0, "text": "?"}))
    s.nar("On the steps, he found something shiny. It was a little glass slipper!", ("walk", "pr", 640, 612, {"at": 0.3, "speed": 120}), ("pose", "pr", "think", {"at": 1.4}),
          ("hide", "sl", {"at": 3.4}), ("hold", "pr", "slipper", {"at": 3.4}), ("pose", "pr", "happy", {"at": 3.4}), ("sfx", "ding", {"at": 3.4}), ("fx", "sparkle", "pr", 0, {"at": 3.4, "dur": 3.0, "r": 130}))
    s.say("pr", "I will find the girl who fits this glass slipper, and she will be my princess!", ("pose", "pr", "cheer"), ("hop", "pr", {"at": "60%"}), ("cam", 640, 450, 1.25, {"dur": 2.0}), tail=0.6)

    # ---------------------------------------------------------------- 7 the prince looks for the girl
    s = t.scene("The search", "meadow", mood="calm", title="The search")
    for i, (cx, wall, roof) in enumerate(CIN_HOUSES):
        s.prop("h%d" % i, "cottage", cx, 606, 0.8, wall=wall, roof=roof, door=0.0)
    s.actor("pr", "girl", -160, 652, 0.95, face=1, hold="cushion", **PRINCE)
    s.actor("vg", "girl", 640, 642, 0.95, face=-1, show=False, dress="#FF8FB8", hair="#7A4A2A")
    s.nar("The next day, the prince carried the glass slipper to every house in the land.", ("walk", "pr", 390, 652, {"fit": True}), ("fx", "sparkle", "pr", 0, {"at": 1.0, "dur": 4.0, "r": 120}))
    s.nar("He asked every girl to try it on.", ("pose", "pr", "talk"), ("set", "h1", "door", 1.0, {"at": 0.3, "dur": 0.6}), ("show", "vg", {"at": 0.9}),
          ("walk", "vg", 530, 650, {"at": 1.1, "speed": 110}), ("pose", "vg", "happy", {"at": 2.4}))
    s.nar("But the slipper did not fit anyone.", ("pose", "pr", "shrug"), ("pose", "vg", "sad"), ("fx", "mark", "vg", -95, {"at": 0.3, "dur": 1.7, "text": "?"}),
          ("hide", "vg", {"at": 2.4}), ("set", "h1", "door", 0.0, {"at": 2.6, "dur": 0.6}))
    s.nar("At last, the prince came to Cinderella's house.", ("walk", "pr", 1500, 652, {"at": 0.3, "speed": 230, "pose": "walk"}), ("pose", "pr", "happy", {"at": 0.0}))

    s = t.scene("Cinderella's house", "room", mood="happy", title="Try the slipper")
    s.actor("sm", "girl", 130, 640, 0.95, face=1, **STEP_MA)
    s.actor("s2", "girl", 330, 648, 0.95, face=1, **STEP_2)
    s.actor("s1", "girl", 520, 650, 0.95, face=1, **STEP_1)
    s.actor("pr", "girl", 1500, 652, 0.95, face=-1, hold="cushion", **PRINCE)
    s.actor("cin", "girl", 1500, 664, 0.95, face=-1, hold="broom", **CIN_RAGS)
    s.actor("cing", "girl", 1150, 664, 0.95, face=-1, show=False, **CIN_GOWN)
    s.nar("Knock, knock, knock! The prince was at the door.", ("sfx", "knock", {"at": 0.5, "gain": 0.9}), ("walk", "pr", 880, 652, {"at": 1.3, "speed": 210}),
          ("pose", "sm", "surprised", {"at": 1.4}), ("pose", "s1", "surprised", {"at": 1.4}), ("pose", "s2", "surprised", {"at": 1.4}))
    s.say("pr", "Please, everybody! Try on the glass slipper.", ("pose", "pr", "happy"), ("pose", "sm", "idle"), ("pose", "s1", "happy"), ("pose", "s2", "happy"))
    s.nar("One! The first stepsister tried.", ("walk", "s1", 720, 650, {"at": 0.2, "speed": 230}), ("fx", "mark", "s1", -95, {"at": 1.2, "dur": 6.5, "text": "1"}))
    s.say("s1", "Ouch! It is too small for me!", ("pose", "s1", "scared"), ("hop", "s1", {"at": "60%"}))
    s.nar("Two! The second stepsister tried.", ("pose", "s1", "sad"), ("walk", "s1", 520, 650, {"at": 0.0, "speed": 260}), ("walk", "s2", 720, 650, {"at": 0.9, "speed": 210}),
          ("fx", "mark", "s2", -95, {"at": 2.0, "dur": 6.5, "text": "2"}))
    s.say("s2", "Oh dear! It is too small for me, too!", ("pose", "s2", "scared"), ("hop", "s2", {"at": "60%"}))
    s.nar("Then Cinderella came out of the kitchen.", ("pose", "s2", "sad"), ("walk", "s2", 330, 648, {"at": 0.0, "speed": 260}), ("walk", "cin", 1150, 664, {"at": 0.3, "speed": 250}),
          ("pose", "sm", "surprised", {"at": 1.0}))
    s.say("cin", "May I try the slipper, please?", ("pose", "cin", "happy"), ("hold", "cin", None, {"at": "20%"}))
    s.say("sm", "Cinderella? Do not be silly!", ("pose", "sm", "proud"), ("pose", "cin", "sad", {"at": "40%"}))
    s.say("pr", "Every girl can try. Please, try it on.", ("walk", "pr", 1020, 652, {"at": 0.2, "speed": 200}), ("pose", "pr", "happy"), ("pose", "cin", "happy", {"at": "40%"}))
    s.nar("Three! Then Cinderella tried.", ("fx", "mark", "cin", -95, {"at": 0.4, "dur": 7.0, "text": "3"}), ("pose", "cin", "think"))
    s.nar("And the glass slipper fit her perfectly!", ("hold", "pr", None, {"at": 0.6}), ("sfx", "tada", {"at": 0.9}), ("fx", "sparkle", "cin", 0, {"at": 0.8, "dur": 3.5, "r": 150}),
          ("pose", "cin", "cheer", {"at": 0.9}), ("hop", "cin", {"at": 1.3}), ("pose", "pr", "surprised", {"at": 0.8}), ("fx", "hearts", "pr", 0, {"at": 1.6, "dur": 3.0}))
    s.say("cin", "And here is the other slipper!", ("hold", "cin", "slipper", {"at": "35%"}), ("pose", "cin", "happy"), ("fx", "sparkle", "cin", 0, {"at": "40%", "dur": 2.5, "r": 130}))
    s.nar("Sparkle, sparkle! Her sparkly gown was back again!", ("hold", "cin", None, {"at": 0.5}), *_swap("cin", "cing", 0.7), ("pose", "cing", "cheer", {"at": 1.4}),
          ("fx", "sparkle", "cing", 0, {"at": 1.2, "dur": 4.0, "r": 150}), ("pose", "sm", "surprised"), ("pose", "s1", "surprised"), ("pose", "s2", "surprised"))
    s.say("pr", "It is you! You are the girl from the ball!", ("pose", "pr", "cheer"), ("hop", "pr", {"at": "50%"}), ("pose", "cing", "happy"))

    # ---------------------------------------------------------------- 8 happily ever after
    s = t.scene("The royal wedding", "ballroom", mood="triumph", title="Happily ever after")
    s.actor("sm", "girl", 130, 628, 0.95, face=1, **STEP_MA)
    s.actor("s1", "girl", 300, 636, 0.95, face=1, **STEP_1)
    s.actor("s2", "girl", 460, 628, 0.95, face=1, **STEP_2)
    s.actor("cing", "girl", 640, 676, 0.95, face=1, **CIN_GOWN)
    s.actor("pr", "girl", 820, 676, 0.95, face=-1, **PRINCE)
    s.actor("fg", "girl", 1090, 640, 0.95, face=-1, hold="wand", **FAIRY)
    s.nar("Cinderella and the prince were married, in the big, beautiful castle.", ("pose", "cing", "dance", {"at": 0.4}), ("pose", "pr", "dance", {"at": 0.4}), ("pose", "fg", "cheer", {"at": 0.8}),
          ("fx", "hearts", "cing", 0, {"at": 0.8, "dur": 5.0}), ("fx", "sparkle", 730, 430, {"at": 0.4, "dur": 5.0, "r": 320}))
    s.say("sm", "We are so sorry, Cinderella. We were not kind to you.", ("pose", "sm", "sad"), ("pose", "s1", "sad"), ("pose", "s2", "sad"), ("pose", "cing", "idle"), ("pose", "pr", "idle"))
    s.say("cing", "That is all right. I forgive you.", ("pose", "cing", "happy"), ("pose", "sm", "surprised", {"at": "60%"}), ("fx", "hearts", "cing", 0, {"at": "40%", "dur": 3.5}))
    s.nar("Cinderella was kind to everybody, even to people who were not kind to her.", ("pose", "sm", "happy"), ("pose", "s1", "happy"), ("pose", "s2", "happy"), ("pose", "cing", "happy"),
          ("pose", "pr", "happy"), ("fx", "sparkle", 640, 420, {"at": 0.4, "dur": 5.0, "r": 340}))
    s.nar("And they all lived happily ever after.", *[("pose", i, "cheer", {"at": 0.4}) for i in ("sm", "s1", "s2", "cing", "pr", "fg")], ("hop", "cing", {"at": 0.9}), ("hop", "pr", {"at": 1.2}),
          ("fx", "confetti", 0, 0, {"at": 0.4, "dur": 60.0}), ("fx", "sparkle", 640, 330, {"at": 0.3, "dur": 5.0, "r": 380}), tail=0.8)

    _outro(t, "Remember, little ones: be kind and brave, and good things will come to you.", caption="Be kind and brave!")
    return t


# ================================================================================================ snow white and the seven dwarfs
SNOW = dict(gown="#F4F8FF", hair="#231F2A", shoe="#E2574C", hat_kind="bow", hat_color="#E2362F")       # skin white as snow, hair black as night, a red bow
QUEEN = dict(gown="#7A2E8E", hair="#B8342B", shoe="#4A1C57", hat_kind="crown")
OLDWOMAN = dict(dress="#4A4358", granny="#8C6A4F", hair="#C9C9D2")                                     # the queen in disguise
SW_PRINCE = dict(prince="#C8453B", hair="#8A5A2B", hat_kind="crown")
DWARFS = (("red", "#E2574C"), ("orange", "#FF9A3D"), ("yellow", "#FFD21F"), ("green", "#3DB54A"), ("blue", "#3E8EDE"), ("purple", "#9B5CE0"), ("pink", "#FF6FA8"))
DW_K = 0.62
DW_IDS = ["d%d" % i for i in range(7)]
DW_X = [470 + 120 * i for i in range(7)]       # the dwarfs in a row in front of the cottage (outside)
DW_IN = [760 - 110 * i for i in range(7)]       # ... and inside, in a row in front of their beds (the first dwarf is the nearest to Snow White)
DW_BACK = [760 - 95 * i for i in range(7)]      # the dwarfs around Snow White on the ground (the first is the nearest)
FL_X = [110, 240, 370, 880, 985, 1090, 1195]       # the dwarfs around the bed of flowers (3 on the left, 4 on the right)
BED_X = [250 + 150 * i for i in range(7)]
MARKCOL = ["#E2362F", "#F07A12", "#D9A400", "#2E9E3A", "#2F7FD8", "#8A4FD8", "#F0508E"]       # (darker colours of the rainbow: text on a white circle)


def _dw(i):
    """The i-th dwarf: a cardigan and a pointed cap in his own rainbow colour, a long white beard."""
    col = DWARFS[i][1]
    return dict(gramps=col, hair="#F4F4F8", beard="#EEEEF4", hat_kind="pointy", hat_color=col)


def snow_white(lang="en"):
    t = Tale("tale-snow-white", "Snow White and the Seven Dwarfs | Fairy Tale Story for Kids | Bibi Buzz TV",
             "Snow White is a kind princess with skin as white as snow, lips as red as a rose and hair as black as night. When the jealous queen sends her away, she runs "
             "into the forest and finds a tiny cottage with seven little beds. Meet the seven dwarfs, one for every color of the rainbow, and count them from one to seven! "
             "But the queen is not finished yet. Watch the classic fairy tale about kindness and about never opening the door to strangers, in a gentle, colorful animated "
             "story in simple English for toddlers and preschoolers.",
             TAGS + ["snow white", "snow white story", "snow white fairy tale", "seven dwarfs", "princess story", "counting story", "colors for kids", "rainbow colors"],
             {"nar": NAR, "snow": (ANA, "+4%", "+14Hz"), "queen": (ARIA, "-14%", "-18Hz"), "mir": (GUY, "-20%", "-8Hz"), "dw": (GUY, "+12%", "+26Hz"),
              "old": (ARIA, "-12%", "-26Hz"), "pr": (GUY, "-2%", "+0Hz")}, lang=lang)
    t.bubble_tint = {"snow": "#E3F4FF", "queen": "#EBDDFF", "mir": "#E3F0FF", "dw": "#FFF0CF", "old": "#E7E1EE", "pr": "#DDEBFF"}
    t.bubble_tint.update({i: "#FFF0CF" for i in DW_IDS})
    t.cover = dict(bg="meadow", title=("SNOW WHITE",), size=124, gap=124,
                   actors=[(DW_IDS[i], "girl", x, y, 0.8, f, "happy", dict(_dw(i))) for i, (x, y, f) in enumerate(
                       ((95, 708, 1), (225, 714, 1), (355, 708, 1), (925, 708, -1), (1035, 714, -1), (1145, 708, -1), (1245, 714, -1)))] +
                   [("snow", "girl", 640, 716, 1.6, 1, "happy", dict(SNOW, hold="apple"))])
    _intro(t, ("SNOW WHITE",), "Today's story is... Snow White!")

    # ---------------------------------------------------------------- 1 a princess as white as snow, and a queen with a magic mirror
    s = t.scene("The castle", "ballroom_day", mood="calm", title="A princess as white as snow")
    s.actor("mir", "mirror", 1120, 690, 0.8, face=-1)
    s.actor("snow", "girl", 330, 676, 0.95, face=1, **SNOW)
    s.actor("queen", "girl", 1560, 676, 0.95, face=-1, **QUEEN)
    s.nar("Once upon a time, there was a kind princess named Snow White.", ("pose", "snow", "curtsy", {"at": 0.3}), ("fx", "sparkle", "snow", 0, {"at": 0.6, "dur": 3.0, "r": 130}))
    s.nar("Her skin was as white as snow, her lips were as red as a rose, and her hair was as black as night.", ("pose", "snow", "happy", {"at": 0.3}),
          ("fx", "sparkle", "snow", 0, {"at": 0.4, "dur": 8.0, "r": 150}), ("fx", "hearts", "snow", 0, {"at": 3.6, "dur": 3.0}))
    s.nar("Snow White had a stepmother. She was the queen, and she had a magic mirror.", ("walk", "queen", 880, 676, {"at": 0.4, "speed": 260, "pose": "walk"}),
          ("pose", "snow", "idle", {"at": 0.3}), ("fx", "sparkle", "mir", 130, {"at": 3.2, "dur": 3.0, "r": 120}))
    s.say("queen", "Mirror, mirror, on the wall, who is the fairest of them all?", ("pose", "queen", "proud"), ("fx", "sparkle", "mir", 130, {"at": "50%", "dur": 3.0, "r": 120}), ("sfx", "ding", {"at": "55%"}))
    s.say("mir", "You are fair, my queen. But Snow White is fairer still!", ("pose", "mir", "talk"), ("fx", "sparkle", "mir", 130, {"at": 0.2, "dur": 4.0, "r": 140}), ("pose", "queen", "surprised", {"at": "70%"}))
    s.nar("The queen was so jealous and so angry that she stamped her feet!", ("pose", "queen", "angry", {"at": 0.4}), ("fx", "mark", "queen", -95, {"at": 0.6, "dur": 3.0, "text": "!"}), ("sfx", "thud", {"at": 0.7}), ("sfx", "thud", {"at": 1.2}))
    s.say("queen", "Snow White, you must go away from my castle!", ("pose", "queen", "angry"), ("walk", "queen", 700, 676, {"at": 0.2, "speed": 150, "pose": "walk"}), ("pose", "snow", "scared", {"at": 0.4}))

    # ---------------------------------------------------------------- 2 into the dark forest, and a little path
    s = t.scene("The dark forest", "forest_dusk", mood="tense", title="Into the forest")
    s.actor("snow", "girl", -200, 664, 0.95, face=1, **SNOW)
    for who, x, y in (("bibi", 1520, 590), ("pip", 1680, 610), ("mo", 1840, 612), ("lila", 2000, 600)):
        s.actor(who, who, x, y, 0.9)
    s.nar("Snow White ran away, deep into the dark forest.", ("walk", "snow", 420, 664, {"fit": True, "pose": "run"}), ("pose", "snow", "scared", {"at": -0.05}))
    s.nar("It was very dark, and Snow White was very scared.", ("pose", "snow", "scared"), ("fx", "mark", "snow", -95, {"at": 0.5, "dur": 3.0, "text": "!"}), ("sfx", "wind", {"at": 0.2}))
    s.say("snow", "Oh dear! Where can I go?", ("pose", "snow", "sad"), ("pose", "snow", "think", {"at": "70%"}))
    s.nar("Then, some little friends came to help her.", ("pose", "snow", "surprised", {"at": 0.9}),
          ("walk", "bibi", 860, 590, {"at": 0.3, "speed": 330}), ("walk", "pip", 1010, 610, {"at": 0.5, "speed": 330}), ("walk", "mo", 1150, 612, {"at": 0.7, "speed": 330}), ("walk", "lila", 1290, 600, {"at": 0.9, "speed": 330}),
          ("fx", "sparkle", 1050, 480, {"at": 0.8, "dur": 3.0, "r": 260}))
    s.say("snow", "Hello, little friends! Can you show me the way?", ("pose", "snow", "happy"), ("hop", "snow", {"at": "50%"}), ("hop", "bibi", {"at": "60%"}), ("hop", "pip", {"at": "65%"}))
    s.nar("The friends led her along a little path, to a tiny cottage.", ("pose", "snow", "happy"), ("walk", "snow", 1500, 664, {"at": 0.5, "speed": 130, "pose": "walk"}),
          ("walk", "bibi", 1400, 590, {"at": 0.2, "speed": 140}), ("walk", "pip", 1520, 610, {"at": 0.2, "speed": 140}), ("walk", "mo", 1640, 612, {"at": 0.2, "speed": 140}), ("walk", "lila", 1760, 600, {"at": 0.2, "speed": 140}),
          tail=0.3)

    # ---------------------------------------------------------------- 3 the tiny cottage
    s = t.scene("The tiny cottage", "meadow_dusk", mood="calm", title="The tiny cottage")
    s.prop("home", "cottage", 930, 566, 0.85, wall="#FFF1D0", roof="#D9654F", door=0.0)
    s.actor("snow", "girl", -220, 640, 0.95, face=1, **SNOW)
    for who, x, y in (("bibi", -360, 590), ("pip", -500, 610), ("mo", -640, 612), ("lila", -780, 600)):
        s.actor(who, who, x, y, 0.9)
    s.nar("Soon, Snow White came to a tiny little cottage.", ("walk", "snow", 700, 640, {"fit": True, "pose": "walk"}), ("walk", "bibi", 330, 590, {"fit": True}), ("walk", "pip", 450, 610, {"fit": True}),
          ("walk", "mo", 570, 612, {"fit": True}), ("walk", "lila", 190, 600, {"fit": True}))
    s.nar("She went up to the little door. Knock, knock, knock!", ("walk", "snow", 820, 640, {"dur": 1.4}), ("pose", "snow", "knock", {"at": "58%"}), ("sfx", "knock", {"at": "58%", "gain": 0.9}))
    s.say("snow", "Hello? Is anybody home?", ("pose", "snow", "idle"), ("hop", "bibi", {"at": "60%"}))
    s.nar("Nobody answered. So Snow White opened the door, and she went inside.", ("set", "home", "door", 1.0, {"at": 0.4, "dur": 0.8}), ("sfx", "creak", {"at": 0.4, "gain": 0.5}), ("pose", "snow", "happy", {"at": 0.6}),
          ("walk", "snow", 905, 608, {"at": 1.6, "dur": 1.0}), ("hide", "snow", {"at": 2.7}), ("set", "home", "door", 0.0, {"at": 3.2, "dur": 0.6}),
          ("pose", "bibi", "wave", {"at": 3.0}), tail=0.3)

    # ---------------------------------------------------------------- 4 seven tiny beds
    s = t.scene("Seven tiny beds", "room", mood="happy", title="Seven tiny beds")
    for i in range(7):
        s.prop("b%d" % i, "bed", BED_X[i], 546, 0.54, size="mid", quilt=DWARFS[i][1])
    s.actor("snow", "girl", -120, 700, 0.95, face=1, zy=900, **SNOW)
    s.nar("Inside the cottage, everything was tiny!", ("walk", "snow", 125, 700, {"fit": True, "pose": "walk"}), ("pose", "snow", "surprised", {"at": "70%"}))
    s.nar("There was a row of little beds. Let us count them!", ("pose", "snow", "happy"), ("fx", "sparkle", 700, 500, {"at": 0.8, "dur": 3.0, "r": 380}))
    for i, (cname, _col) in enumerate(DWARFS):
        art = "An" if cname[0] in "aeiou" else "A"
        s.nar("%s! %s %s bed." % (NUMBERS[i], art, cname), ("pose", "snow", "cheer", {"at": 0.0}), ("hop", "snow", {"at": 0.35}),
              ("fx", "mark", BED_X[i], 432, {"at": 0.15, "dur": 60.0, "text": str(i + 1), "color": MARKCOL[i]}), ("sfx", "pop", {"at": 0.15}),
              ("fx", "sparkle", BED_X[i], 500, {"at": 0.15, "dur": 1.6, "r": 80}), tail=0.25 if i < 6 else 0.5)
    s.nar("Snow White was so tired. She lay down across the little beds, and she fell fast asleep.", ("pose", "snow", "tired", {"at": 0.2}), ("walk", "snow", 880, 520, {"at": 0.4, "speed": 330}),
          ("pose", "snow", "sleep", {"at": 2.0}), ("tilt", "snow", 84, {"at": 2.0, "dur": 0.9}), ("fx", "zzz", 1090, 420, {"at": 3.0, "dur": 12.0}), tail=0.3)

    # ---------------------------------------------------------------- 5 the seven dwarfs come home
    s = t.scene("The seven dwarfs", "sunset", mood="happy", title="The seven dwarfs")
    s.prop("home", "cottage", 250, 566, 0.85, wall="#FFF1D0", roof="#D9654F", door=0.0)
    for i in range(7):
        s.actor(DW_IDS[i], "girl", 1500 + 120 * i, 640, DW_K, face=-1, hold="pickaxe", **_dw(i))
    s.nar("When the sun went down, seven little men came marching home from work.", *[("walk", DW_IDS[i], DW_X[i], 640, {"fit": True, "pose": "walk"}) for i in range(7)],
          ("fx", "notes", DW_IDS[0], -60, {"at": 0.5, "dur": 5.0}), ("fx", "notes", DW_IDS[4], -60, {"at": 1.5, "dur": 4.0}))
    s.nar("They were the seven dwarfs! Let us count them!", *[("pose", DW_IDS[i], "happy", {"at": 0.2 + 0.1 * i}) for i in range(7)])
    for i, (cname, _col) in enumerate(DWARFS):
        s.nar("%s! The %s dwarf." % (NUMBERS[i], cname), ("hop", DW_IDS[i], {"at": 0.2}), ("pose", DW_IDS[i], "cheer", {"at": 0.0}), ("fx", "mark", DW_IDS[i], -105, {"at": 0.1, "dur": 60.0, "text": str(i + 1), "color": MARKCOL[i]}),
              ("sfx", "pop", {"at": 0.1}), ("fx", "sparkle", DW_IDS[i], 30, {"at": 0.15, "dur": 1.4, "r": 70}), tail=0.22 if i < 6 else 0.5)
    s.nar("Each dwarf had a hat in the same color as his bed!", ("pose", DW_IDS[0], "wave", {"at": 0.6}), *[("pose", DW_IDS[i], "proud", {"at": 0.3 + 0.12 * i}) for i in range(1, 7)], tail=0.3)

    # ---------------------------------------------------------------- 6 somebody is sleeping in our beds
    s = t.scene("Who is sleeping here?", "room_night", mood="sneaky", title="Somebody is sleeping here")
    for i in range(7):
        s.prop("b%d" % i, "bed", BED_X[i], 546, 0.54, size="mid", quilt=DWARFS[i][1])
    s.actor("snow", "girl", 880, 520, 0.95, face=1, zy=900, **SNOW)
    s.wait(0.05, ("pose", "snow", "sleep"), ("tilt", "snow", 84, {"at": 0.0, "dur": 0.01}))
    for i in range(7):
        s.actor(DW_IDS[i], "girl", -150 - 110 * i, 700, DW_K, face=1, hold="pickaxe", **_dw(i))
    s.nar("The seven dwarfs went into their little cottage.", *[("walk", DW_IDS[i], DW_IN[i], 700, {"fit": True, "pose": "walk"}) for i in range(7)], ("fx", "zzz", 1090, 420, {"at": 0.0, "dur": 40.0}))
    s.say("d0", "Oh my! Somebody is sleeping in our beds!", ("pose", "d0", "surprised"), *[("pose", DW_IDS[i], "surprised", {"at": 0.2}) for i in range(1, 7)],
          ("fx", "mark", "d0", -105, {"at": 0.3, "dur": 2.6, "text": "!"}), voice="dw")
    s.say("d4", "She is so pretty!", ("pose", "d4", "happy"), ("pose", "d0", "idle"), ("fx", "hearts", "d4", 0, {"at": "40%", "dur": 3.0}), voice="dw")
    s.say("d2", "Shh! She looks very tired. Let her sleep.", ("pose", "d2", "sly"), ("pose", "d4", "idle"), voice="dw")
    s.nar("So the seven dwarfs were as quiet as little mice, and Snow White slept all night long.", *[("pose", DW_IDS[i], "sly", {"at": 0.2 + 0.1 * i}) for i in range(7)], ("sfx", "snore", {"at": 1.0}),
          ("fx", "zzz", 1090, 420, {"at": 0.0, "dur": 8.0}), tail=0.5)

    # ---------------------------------------------------------------- 7 a new home
    s = t.scene("A new home", "room", mood="happy", title="A new home")
    for i in range(7):
        s.prop("b%d" % i, "bed", BED_X[i], 546, 0.54, size="mid", quilt=DWARFS[i][1])
    s.actor("snow", "girl", 880, 520, 0.95, face=1, zy=900, **SNOW)
    s.wait(0.05, ("pose", "snow", "sleep"), ("tilt", "snow", 84, {"at": 0.0, "dur": 0.01}))
    for i in range(7):
        s.actor(DW_IDS[i], "girl", DW_IN[i], 700, DW_K, face=1, **_dw(i))
    s.nar("In the morning, Snow White woke up. And she saw seven little men!", ("tilt", "snow", 0, {"at": 1.4, "dur": 0.6}), ("pose", "snow", "surprised", {"at": 1.5}), ("hop", "snow", {"at": 1.6}),
          ("fx", "mark", "snow", -95, {"at": 1.7, "dur": 2.4, "text": "!"}), ("walk", "snow", 880, 690, {"at": 3.6, "speed": 170, "pose": "walk"}), *[("pose", DW_IDS[i], "wave", {"at": 2.6 + 0.1 * i}) for i in range(7)])
    s.say("snow", "Oh! Hello! Who are you?", ("pose", "snow", "happy"), *[("pose", DW_IDS[i], "idle") for i in range(7)])
    s.say("d0", "We are the seven dwarfs! Who are you?", ("pose", "d0", "happy"), ("pose", "snow", "idle"), voice="dw")
    s.say("snow", "I am Snow White. The queen wants me to go away.", ("pose", "snow", "sad"), ("pose", "d0", "idle"))
    s.say("d3", "Poor Snow White! Please stay with us. You will be safe here.", ("pose", "d3", "happy"), ("pose", "snow", "idle"), *[("pose", DW_IDS[i], "happy", {"at": "50%"}) for i in (0, 1, 5, 6)], voice="dw")
    s.say("snow", "Oh, thank you! I will cook and clean for you!", ("pose", "snow", "cheer"), ("hop", "snow", {"at": "50%"}), ("fx", "hearts", "snow", 0, {"at": "30%", "dur": 3.5}))
    s.nar("And so, Snow White lived in the little cottage, and she was very happy there.", ("pose", "snow", "happy"), *[("pose", DW_IDS[i], "cheer", {"at": 0.3 + 0.1 * i}) for i in range(7)],
          ("fx", "sparkle", 640, 520, {"at": 0.3, "dur": 4.0, "r": 360}), tail=0.5)

    # ---------------------------------------------------------------- 8 never open the door
    s = t.scene("Be careful!", "meadow", mood="calm", title="Never open the door")
    s.prop("home", "cottage", 300, 566, 0.85, wall="#FFF1D0", roof="#D9654F", door=0.0)
    s.actor("snow", "girl", 440, 640, 0.95, face=1, **SNOW)
    for i in range(7):
        s.actor(DW_IDS[i], "girl", 570 + 100 * i, 650, DW_K, face=-1, hold="pickaxe", **_dw(i))
    s.nar("Every morning, the dwarfs went to work.", ("pose", "d0", "wave", {"at": 0.5}), ("pose", "snow", "wave", {"at": 0.9}), ("fx", "notes", "d3", -60, {"at": 1.0, "dur": 3.0}))
    s.say("d0", "Be careful, Snow White! The wicked queen may come to find you.", ("pose", "d0", "talk"), ("pose", "snow", "idle"), voice="dw")
    s.say("d3", "Never open the door to strangers!", ("pose", "d3", "surprised"), ("pose", "d0", "idle"), ("fx", "mark", "d3", -105, {"at": 0.4, "dur": 2.6, "text": "!"}), ("hop", "d3", {"at": 0.3}), voice="dw")
    s.say("snow", "I promise! I will never open the door to strangers.", ("pose", "snow", "happy"), ("hop", "snow", {"at": "40%"}), ("pose", "d3", "idle"))
    s.nar("Then the dwarfs waved goodbye, and they marched off to work.", ("pose", "snow", "wave", {"at": 0.3}), *[("walk", DW_IDS[i], 1500 + 100 * i, 650, {"at": 0.4 + 0.05 * i, "speed": 150, "pose": "walk"}) for i in range(7)], tail=0.4)

    # ---------------------------------------------------------------- 9 the queen's plan
    s = t.scene("The queen's plan", "ballroom_day", mood="sneaky", title="The queen's plan")
    s.actor("mir", "mirror", 1120, 690, 0.8, face=-1)
    s.actor("queen", "girl", 1560, 676, 0.95, face=-1, **QUEEN)
    s.actor("old", "girl", 760, 676, 0.95, face=-1, show=False, hold="apples", **OLDWOMAN)
    s.nar("Back at the castle, the queen asked her magic mirror once more.", ("walk", "queen", 760, 676, {"fit": True, "pose": "walk"}))
    s.say("queen", "Mirror, mirror, on the wall, who is the fairest of them all?", ("pose", "queen", "proud"), ("fx", "sparkle", "mir", 130, {"at": "50%", "dur": 3.0, "r": 120}), ("sfx", "ding", {"at": "55%"}))
    s.say("mir", "You are fair, my queen. But Snow White, in the little cottage, is fairer still!", ("pose", "mir", "talk"), ("fx", "sparkle", "mir", 130, {"at": 0.2, "dur": 4.0, "r": 140}), ("pose", "queen", "surprised", {"at": "70%"}))
    s.nar("The queen was so angry that she shook all over!", ("pose", "queen", "angry", {"at": 0.3}), ("fx", "mark", "queen", -95, {"at": 0.5, "dur": 3.0, "text": "!"}), ("sfx", "thud", {"at": 0.6}), ("sfx", "thud", {"at": 1.1}))
    s.say("queen", "I will make her fall asleep, with a magic apple!", ("pose", "queen", "sly"), ("hold", "queen", "apple", {"at": "30%"}), ("fx", "glow", 714, 566, {"at": "40%", "dur": 3.0, "r": 70, "color": "#C9FFB0"}), ("fx", "sparkle", "queen", -20, {"at": "40%", "dur": 3.0, "r": 130}))
    s.nar("She said a magic spell over the biggest, reddest apple.", ("pose", "queen", "proud"), ("fx", "glow", 714, 566, {"at": 0.4, "dur": 4.2, "r": 80, "color": "#C9FFB0"}), ("fx", "sparkle", "queen", -20, {"at": 0.5, "dur": 4.0, "r": 170}), ("sfx", "sparkle", {"at": 0.6}))
    s.nar("Then, poof! The queen turned into a little old woman.", *_swap("queen", "old", 0.8, y=90), ("pose", "old", "sly", {"at": 1.6}), tail=0.5)

    # ---------------------------------------------------------------- 10 the old woman and the red apple
    s = t.scene("The red apple", "meadow", mood="sneaky", title="The red apple")
    s.prop("home", "cottage", 900, 566, 0.85, wall="#FFF1D0", roof="#D9654F", door=0.0)
    s.actor("snow", "girl", 905, 608, 0.95, face=1, show=False, **SNOW)
    s.actor("old", "girl", -200, 640, 0.95, face=1, hold="apples", **OLDWOMAN)
    s.nar("The next day, a little old woman came to the cottage.", ("walk", "old", 640, 640, {"fit": True, "speed": 100, "pose": "walk"}))
    s.nar("She went up to the door. Knock, knock, knock!", ("walk", "old", 790, 640, {"dur": 1.2}), ("pose", "old", "knock", {"at": "58%"}), ("sfx", "knock", {"at": "58%", "gain": 0.9}))
    s.say("snow", "Who is there?", ("pose", "old", "idle"))
    s.say("old", "I am just a poor old woman. Would you like a nice, red apple, my dear?", ("pose", "old", "happy"))
    s.nar("Snow White forgot what the dwarfs had said. She opened the door.", ("set", "home", "door", 1.0, {"at": 0.8, "dur": 0.8}), ("sfx", "creak", {"at": 0.8, "gain": 0.5}), ("show", "snow", {"at": 1.5}),
          ("pose", "snow", "happy", {"at": 1.5}), ("fx", "mark", "snow", -95, {"at": 2.4, "dur": 2.4, "text": "!"}), tail=0.3)
    s.say("old", "Here, try this apple! It is so sweet and juicy!", ("pose", "old", "happy"), ("hold", "old", "apple", {"at": "25%"}), ("fx", "sparkle", "old", 0, {"at": "35%", "dur": 3.0, "r": 100}))
    s.say("snow", "Oh, it looks so yummy! Thank you!", ("pose", "snow", "happy"), ("hold", "snow", "apple", {"at": "55%"}), ("hold", "old", None, {"at": "55%"}))
    s.nar("Snow White took one little bite...", ("pose", "snow", "eat"), ("sfx", "munch", {"at": 0.9}), tail=0.3)
    s.nar("...and she fell fast asleep!", ("pose", "snow", "dizzy"), ("fx", "dizzy", "snow", 0, {"at": 0.2, "dur": 1.2}), ("hold", "snow", None, {"at": 0.9}), ("pose", "snow", "sleep", {"at": 1.2}),
          ("tilt", "snow", 84, {"at": 1.2, "dur": 0.5}), ("sfx", "thud", {"at": 1.6}), ("fx", "dust", 1000, 640, {"at": 1.6, "dur": 1.0, "size": 1.1, "sfx": False}), ("fx", "zzz", 1100, 540, {"at": 2.2, "dur": 12.0}), tail=0.4)
    s.say("old", "Hee, hee, hee! Now I am the fairest of them all!", ("pose", "old", "laugh"), ("walk", "old", -250, 640, {"at": "62%", "speed": 280, "pose": "run"}), ("fx", "mark", "old", -95, {"at": "30%", "dur": 2.0, "text": "!"}), tail=0.3)

    # ---------------------------------------------------------------- 11 the dwarfs come back
    s = t.scene("Poor Snow White", "meadow_dusk", mood="sad", title="Poor Snow White")
    s.prop("home", "cottage", 900, 566, 0.85, wall="#FFF1D0", roof="#D9654F", door=0.0)
    s.actor("snow", "girl", 905, 608, 0.95, face=1, **SNOW)
    s.wait(0.05, ("pose", "snow", "sleep"), ("tilt", "snow", 84, {"at": 0.0, "dur": 0.01}), ("fx", "zzz", 1100, 540, {"at": 0.0, "dur": 40.0}))
    for i in range(7):
        s.actor(DW_IDS[i], "girl", -150 - 100 * i, 650, DW_K, face=1, hold="pickaxe", **_dw(i))
    s.nar("That evening, the dwarfs came home, and they saw Snow White on the ground!", *[("walk", DW_IDS[i], DW_BACK[i], 650, {"fit": True, "pose": "run"}) for i in range(7)],
          *[("pose", DW_IDS[i], "scared", {"at": "85%"}) for i in range(7)], ("fx", "mark", "d0", -105, {"at": "88%", "dur": 3.0, "text": "!"}))
    s.say("d0", "Oh no! Snow White! Wake up! Please wake up!", ("pose", "d0", "scared"), *[("hold", DW_IDS[i], None) for i in range(7)], ("hop", "d0", {"at": "40%"}), voice="dw")
    s.nar("But Snow White did not wake up.", *[("pose", DW_IDS[i], "sad", {"at": 0.4}) for i in range(7)])
    s.nar("The seven dwarfs were so sad. They cried and cried.", *[("pose", DW_IDS[i], "sad") for i in range(7)], ("fx", "sweat", "d1", 0, {"at": 0.4, "dur": 3.0}), ("fx", "sweat", "d4", 0, {"at": 1.0, "dur": 3.0}),
          ("fx", "sweat", "d6", 0, {"at": 1.6, "dur": 3.0}), tail=0.5)

    # ---------------------------------------------------------------- 12 a bed of flowers
    s = t.scene("A bed of flowers", "meadow", mood="calm", title="A bed of flowers")
    s.prop("fb", "bed", 640, 650, 1.0, size="big", quilt="#E9F2FF", wood="#FFF4D6", hair="#231F2A", flowers=1.0, girl=1.0, show=False)
    for i in range(7):
        s.actor(DW_IDS[i], "girl", FL_X[i], 676, DW_K, face=1 if FL_X[i] < 640 else -1, **_dw(i))
    s.nar("The dwarfs did not want to leave her alone. So they made a soft bed of flowers, and they laid Snow White on it.", ("fx", "sparkle", 640, 560, {"at": 2.0, "dur": 4.0, "r": 280}),
          ("show", "fb", {"at": 2.0}), *[("pose", DW_IDS[i], "sad", {"at": 0.0}) for i in range(7)], ("sfx", "sparkle", {"at": 2.2}), tail=0.3)
    s.nar("Day and night, the seven dwarfs sat beside her, and they watched over their dear Snow White.", ("cam", 640, 450, 1.18, {"at": 0.4, "dur": 5.0}), ("fx", "zzz", 700, 470, {"at": 0.0, "dur": 9.0}),
          ("fx", "hearts", 640, 520, {"at": 3.0, "dur": 4.0}), tail=0.4)

    # ---------------------------------------------------------------- 13 the prince
    s = t.scene("The prince", "meadow", mood="happy", title="The prince")
    s.prop("fb", "bed", 640, 650, 1.0, size="big", quilt="#E9F2FF", wood="#FFF4D6", hair="#231F2A", flowers=1.0, girl=1.0)
    for i in range(7):
        s.actor(DW_IDS[i], "girl", FL_X[i], 676, DW_K, face=1 if FL_X[i] < 640 else -1, **_dw(i))
    s.actor("pr", "girl", 1560, 702, 0.95, face=-1, **SW_PRINCE)
    s.actor("snow", "girl", 640, 676, 0.95, face=-1, show=False, **SNOW)
    s.nar("One day, a young prince was walking through the forest.", ("walk", "pr", 1090, 702, {"fit": True, "pose": "walk"}), *[("pose", DW_IDS[i], "sad") for i in range(7)])
    s.say("pr", "Who is that beautiful girl?", ("pose", "pr", "surprised"), ("fx", "hearts", "pr", 0, {"at": "40%", "dur": 3.0}))
    s.say("d0", "She is Snow White. She ate a magic apple, and now she cannot wake up.", ("pose", "d0", "sad"), ("pose", "pr", "idle"), voice="dw")
    s.say("pr", "Oh, how sad! May I try to help her?", ("pose", "pr", "think"), ("walk", "pr", 830, 702, {"at": 0.3, "speed": 170}))
    s.say("d3", "Yes, please try!", ("pose", "d3", "happy"), ("hop", "d3", {"at": "30%"}), voice="dw")
    s.nar("The prince bent down, and he gently kissed her hand.", ("walk", "pr", 790, 702, {"at": 0.2, "dur": 0.8}), ("pose", "pr", "curtsy", {"at": 1.2}), ("fx", "hearts", 700, 540, {"at": 2.2, "dur": 3.0}), tail=0.3)
    s.nar("And then... sparkle, sparkle, sparkle! The magic was gone!", ("fx", "sparkle", 640, 520, {"at": 0.4, "dur": 5.0, "r": 300}), ("sfx", "tada", {"at": 0.5}),
          ("set", "fb", "girl", 0.0, {"at": 1.2, "dur": 0.1}), ("show", "snow", {"at": 1.2}), ("pose", "snow", "surprised", {"at": 1.2}), ("hop", "snow", {"at": 1.3}),
          *[("pose", DW_IDS[i], "cheer", {"at": 1.3 + 0.08 * i}) for i in range(7)], ("pose", "pr", "happy", {"at": 1.4}), tail=0.4)
    s.say("snow", "Oh! Where am I? Who are you?", ("pose", "snow", "surprised"), ("face", "snow", 1, {"at": "40%"}), ("pose", "pr", "idle"))
    s.say("pr", "I am a prince. Will you come to my castle, and be my princess?", ("pose", "pr", "happy"), ("face", "snow", 1), ("pose", "snow", "idle"))
    s.say("snow", "Yes, I will! But my seven friends must come, too!", ("pose", "snow", "cheer"), ("hop", "snow", {"at": "55%"}), ("fx", "hearts", "snow", 0, {"at": "30%", "dur": 3.5}))
    s.say("d0", "Hooray!", ("pose", "d0", "cheer"), *[("hop", DW_IDS[i], {"at": 0.1 + 0.07 * i}) for i in range(7)], ("fx", "confetti", 0, 0, {"at": 0.1, "dur": 6.0}), voice="dw", tail=0.5)

    # ---------------------------------------------------------------- 14 happily ever after
    s = t.scene("The royal wedding", "ballroom_day", mood="triumph", title="Happily ever after")
    for i in range(7):
        s.actor(DW_IDS[i], "girl", 90 + 100 * i, 700, DW_K, face=1, **_dw(i))
    s.actor("snow", "girl", 880, 676, 0.95, face=-1, **SNOW)
    s.actor("pr", "girl", 1060, 676, 0.95, face=-1, **SW_PRINCE)
    s.nar("Snow White and the prince were married in the big, beautiful castle, and the seven dwarfs came to the party.", ("pose", "snow", "dance", {"at": 0.6}), ("pose", "pr", "dance", {"at": 0.6}),
          ("fx", "hearts", "snow", 0, {"at": 1.0, "dur": 6.0}), ("fx", "sparkle", 960, 430, {"at": 0.4, "dur": 6.0, "r": 330}), *[("pose", DW_IDS[i], "happy", {"at": 1.0 + 0.1 * i}) for i in range(7)])
    s.nar("They danced, and danced, and danced.", *[("pose", DW_IDS[i], "dance", {"at": 0.2 + 0.1 * i}) for i in range(7)], ("pose", "snow", "dance"), ("pose", "pr", "dance"), ("fx", "notes", "d3", -60, {"at": 0.4, "dur": 4.0}), tail=0.4)
    s.nar("And the wicked queen? She never came back again.", *[("pose", DW_IDS[i], "happy", {"at": 0.2}) for i in range(7)], ("pose", "snow", "happy"), ("pose", "pr", "happy"), tail=0.4)
    s.nar("And they all lived happily ever after.", *[("pose", DW_IDS[i], "cheer", {"at": 0.4}) for i in range(7)], ("pose", "snow", "cheer", {"at": 0.4}), ("pose", "pr", "cheer", {"at": 0.4}), ("hop", "snow", {"at": 0.9}),
          ("hop", "pr", {"at": 1.2}), ("fx", "confetti", 0, 0, {"at": 0.4, "dur": 60.0}), ("fx", "sparkle", 640, 330, {"at": 0.3, "dur": 5.0, "r": 380}), tail=0.8)

    _outro(t, "Remember, little ones: be kind, and never open the door to strangers.", caption="Never open the door to strangers!")
    return t


# ================================================================================================ the elves and the shoemaker
SHOEM = dict(gramps="#B8733A", hair="#E4E4EC", hat_kind="cap", hat_color="#7A4A25")                 # the old shoemaker: a brown cardigan and a flat cap
WIFE = dict(dress="#5BC27A", hair="#E4E4EC", granny="#FF9DB0")                                      # his wife, in a pink shawl
LADY = dict(gown="#8C6BC8", hair="#7B4A2A", shoe="#4A1C57", hat_kind="bow", hat_color="#FFD21F")    # a customer in a fine dress
LORD = dict(prince="#3E8EDE", hair="#4A3A2A", hat_kind="tophat", hat_color="#2A2A3A")               # ... and a gentleman in a top hat
ELF_RAGS1 = dict(dress="#A99A84", hair="#C98A52", shoe="#FFDDBF", hat_kind="pointy", hat_color="#8C7B66")      # elves in old, ragged clothes, with bare feet
ELF_RAGS2 = dict(dress="#98A08A", hair="#8A5A2B", shoe="#FFDDBF", hat_kind="pointy", hat_color="#7C8A6A")
ELF_NEW1 = dict(dress="#E2362F", hair="#C98A52", shoe="#FFD21F", hat_kind="pointy", hat_color="#3DB54A")        # ... and in their new clothes
ELF_NEW2 = dict(dress="#3E8EDE", hair="#8A5A2B", shoe="#FFD21F", hat_kind="pointy", hat_color="#FF9A3D")
EK = 0.5                                                     # the elves are tiny
B_X, B_Y, B_K = 860, 650, 1.25                               # the workbench
BP = [B_X + B_K * (-90 + 80 * i) for i in range(4)]          # where the four things (pairs of shoes, tiny clothes) stand on the bench
BL_X = B_X + B_K * -200                                      # the pile of leather
BT = B_Y + B_K * -130                                        # the top of the bench, where the elves stand
MARK4 = ["#E2362F", "#2F7FD8", "#2E9E3A", "#D9A400"]         # (darker colours of red, blue, green and yellow: text on a white circle)
PAIR_NAMES = ["red", "blue", "green", "yellow"]
GIFT_LINES = ["One! A tiny red coat.", "Two! Tiny blue trousers.", "Three! A tiny green cap.", "Four! Tiny yellow boots."]
ELF_MOUNT = [(760, BT - 14), (950, BT - 14)]                 # the two elves stand here while they work


def elves_shoemaker(lang="en"):
    t = Tale("tale-elves-shoemaker", "The Elves and the Shoemaker | Fairy Tale Story for Kids | Bibi Buzz TV",
             "A kind old shoemaker and his wife are so poor that they have only one piece of leather left. But every morning, a beautiful pair of shoes is waiting on the bench... "
             "then two pairs... and then four! Who is helping them in the night? Count the pairs of shoes from one to four, learn the colors red, blue, green and yellow, "
             "and meet two tiny elves. Watch the classic fairy tale about kindness and about saying thank you, in a gentle, colorful animated story in simple English for toddlers "
             "and preschoolers.",
             TAGS + ["the elves and the shoemaker", "elves and the shoemaker story", "elves story", "shoemaker story", "counting story", "colors for kids", "learn colors", "say thank you"],
             {"nar": NAR, "shoe": (GUY, "-8%", "-10Hz"), "wife": (ARIA, "-4%", "-6Hz"), "lady": (ANA, "-4%", "+0Hz"), "lord": (GUY, "-14%", "-24Hz"),
              "e1": (GUY, "+16%", "+34Hz"), "e2": (ANA, "+12%", "+22Hz")}, lang=lang)
    t.bubble_tint = {"shoe": "#FFF0CF", "wife": "#FFE3EE", "lady": "#EBDDFF", "lord": "#DDEBFF", "e1": "#E3FFD9", "e2": "#FFE9C7", "e1n": "#E3FFD9", "e2n": "#FFE9C7"}
    t.cover = dict(bg="room", title=("THE ELVES AND", "THE SHOEMAKER"), size=100, gap=100,
                   props=[("bench", "bench", 650, 716, 1.55, dict(pairs=4.0))],
                   actors=[("shoe", "girl", 170, 708, 1.3, 1, "happy", dict(SHOEM)), ("wife", "girl", 1130, 708, 1.25, -1, "happy", dict(WIFE)),
                           ("e1", "girl", 520, 522, 0.62, 1, "knock", dict(ELF_RAGS1, hold="hammer", zy=900)), ("e2", "girl", 790, 522, 0.62, -1, "stitch", dict(ELF_RAGS2, hold="needle", zy=900))])
    _intro(t, ("THE ELVES AND", "THE SHOEMAKER"), "Today's story is... The Elves and the Shoemaker!")

    # ---------------------------------------------------------------- 1 a kind shoemaker with one piece of leather
    s = t.scene("The shop", "room", mood="calm", title="A kind shoemaker")
    s.prop("bench", "bench", B_X, B_Y, B_K, leather=1.0, pairs=0.0)
    s.actor("shoe", "girl", 470, 676, 1.0, face=1, **SHOEM)
    s.actor("wife", "girl", 300, 676, 0.95, face=1, **WIFE)
    s.nar("Once upon a time, there was a kind old shoemaker and his wife.", ("pose", "shoe", "happy", {"at": 0.3}), ("pose", "wife", "happy", {"at": 0.6}),
          ("fx", "sparkle", "shoe", 0, {"at": 0.5, "dur": 3.0, "r": 150}))
    s.nar("They were very poor. They had only one little piece of leather left.", ("pose", "shoe", "sad", {"at": 0.4}), ("pose", "wife", "sad", {"at": 0.4}),
          ("fx", "sparkle", BL_X, 490, {"at": 2.6, "dur": 2.0, "r": 90}))
    s.nar("It was just enough to make ONE pair of shoes.", ("fx", "mark", BL_X, 430, {"at": 1.6, "dur": 2.6, "text": "1", "color": MARK4[0]}), ("sfx", "pop", {"at": 1.6}),
          ("pose", "shoe", "think", {"at": 0.4}))
    s.say("shoe", "I will cut out the shoes tonight. Tomorrow, I will sew them.", ("pose", "shoe", "talk"), ("walk", "shoe", 560, 676, {"at": 0.2, "dur": 1.0}), ("pose", "wife", "idle"))
    s.nar("So he cut the leather, and he left it on the bench. Then the shoemaker and his wife went to bed.", ("pose", "shoe", "plant", {"at": 0.2}), ("sfx", "knock", {"at": 0.5, "gain": 0.5}),
          ("pose", "shoe", "tired", {"at": 2.6}), ("walk", "wife", -150, 676, {"at": 3.2, "speed": 150, "pose": "walk"}), ("walk", "shoe", -250, 676, {"at": 3.6, "speed": 150, "pose": "walk"}), tail=0.4)

    # ---------------------------------------------------------------- 2 a surprise in the morning
    s = t.scene("Morning", "room", mood="happy", title="A surprise in the morning")
    s.prop("bench", "bench", B_X, B_Y, B_K, leather=0.0, pairs=0.0)
    s.actor("shoe", "girl", -150, 676, 1.0, face=1, **SHOEM)
    s.actor("wife", "girl", -320, 676, 0.95, face=1, **WIFE)
    s.actor("lady", "girl", 1600, 676, 0.95, face=-1, **LADY)
    s.nar("In the morning, the shoemaker came to his bench. And what do you think he saw?", ("walk", "shoe", 530, 676, {"fit": True, "pose": "walk"}), ("walk", "wife", 360, 676, {"fit": True, "pose": "walk"}),
          ("set", "bench", "pairs", 1.0, {"at": "92%", "dur": 0.05}), ("fx", "sparkle", BP[0], 480, {"at": "92%", "dur": 3.0, "r": 140}), ("sfx", "tada", {"at": "92%"}))
    s.say("shoe", "Oh my! A beautiful pair of shoes! Every stitch is perfect!", ("pose", "shoe", "surprised"), ("pose", "wife", "surprised", {"at": 0.2}),
          ("fx", "mark", "shoe", -105, {"at": 0.3, "dur": 2.6, "text": "!"}), ("hop", "shoe", {"at": 0.4}))
    s.say("wife", "But who made them? How strange!", ("pose", "wife", "think"), ("pose", "shoe", "idle"))
    s.nar("Just then, a customer came into the shop.", ("walk", "lady", 760, 676, {"at": 0.3, "speed": 220, "pose": "walk"}), ("pose", "shoe", "happy", {"at": 1.0}), tail=0.2)
    s.say("lady", "What lovely shoes! I will buy them, and I will pay you a lot of gold!", ("pose", "lady", "happy"), ("fx", "sparkle", BP[0], 480, {"at": "70%", "dur": 2.0, "r": 120}),
          ("sfx", "ding", {"at": "80%"}), ("set", "bench", "pairs", 0.0, {"at": "82%", "dur": 0.05}), ("hold", "lady", "box", {"at": "82%"}))
    s.nar("Now the shoemaker had enough gold to buy leather for TWO pairs of shoes.", ("walk", "lady", 1600, 676, {"at": 0.4, "speed": 260, "pose": "walk"}), ("pose", "shoe", "cheer", {"at": 0.4}),
          ("pose", "wife", "cheer", {"at": 0.6}), ("set", "bench", "leather", 2.0, {"at": 2.2, "dur": 0.05}), ("fx", "mark", BL_X, 430, {"at": 2.2, "dur": 60.0, "text": "2", "color": MARK4[1]}),
          ("fx", "sparkle", BL_X, 490, {"at": 2.2, "dur": 2.5, "r": 100}), ("sfx", "pop", {"at": 2.2}), tail=0.4)

    # ---------------------------------------------------------------- 3 more and more shoes: one pair, two pairs, four pairs
    s = t.scene("More shoes", "room", mood="happy", title="More and more shoes")
    s.prop("bench", "bench", B_X, B_Y, B_K, leather=2.0, pairs=0.0)
    s.actor("shoe", "girl", 530, 676, 1.0, face=1, **SHOEM)
    s.actor("wife", "girl", 360, 676, 0.95, face=1, **WIFE)
    s.actor("lord", "girl", 1600, 676, 0.95, face=-1, **LORD)
    s.nar("That night, the shoemaker cut the leather for two pairs of shoes. Then he went to bed.", ("pose", "shoe", "plant", {"at": 0.3}), ("sfx", "knock", {"at": 0.6, "gain": 0.5}),
          ("set", "bench", "leather", 0.0, {"at": 2.6, "dur": 0.05}), ("pose", "shoe", "tired", {"at": 2.6}), ("walk", "wife", -150, 676, {"at": 3.0, "speed": 160, "pose": "walk"}),
          ("walk", "shoe", -250, 676, {"at": 3.3, "speed": 160, "pose": "walk"}), tail=0.3)
    s.nar("In the morning, there were TWO pairs of shoes on the bench! A red pair, and a blue pair.", ("walk", "shoe", 530, 676, {"at": 0.0, "speed": 250, "pose": "walk"}),
          ("walk", "wife", 360, 676, {"at": 0.0, "speed": 250, "pose": "walk"}), ("set", "bench", "pairs", 2.0, {"at": 1.2, "dur": 0.05}), ("fx", "sparkle", BP[0], 480, {"at": 1.2, "dur": 3.0, "r": 150}),
          ("fx", "sparkle", BP[1], 480, {"at": 1.4, "dur": 3.0, "r": 150}), ("sfx", "tada", {"at": 1.2}), ("pose", "shoe", "surprised", {"at": 1.4}), ("pose", "wife", "surprised", {"at": 1.4}))
    s.nar("Again, a gentleman came, and he bought them both. Now the shoemaker could buy leather for FOUR pairs.", ("walk", "lord", 780, 676, {"at": 0.2, "speed": 260, "pose": "walk"}),
          ("hold", "lord", "box", {"at": 2.4}), ("set", "bench", "pairs", 0.0, {"at": 2.4, "dur": 0.05}), ("sfx", "ding", {"at": 2.6}), ("walk", "lord", 1600, 676, {"at": 3.4, "speed": 280, "pose": "walk"}),
          ("set", "bench", "leather", 4.0, {"at": 4.6, "dur": 0.05}), ("fx", "mark", BL_X, 430, {"at": 4.6, "dur": 4.0, "text": "4", "color": MARK4[2]}), ("fx", "sparkle", BL_X, 490, {"at": 4.6, "dur": 2.5, "r": 100}),
          ("sfx", "pop", {"at": 4.6}), ("pose", "shoe", "cheer", {"at": 4.6}), ("pose", "wife", "cheer", {"at": 4.7}), tail=0.3)
    s.nar("That night, he cut the leather for four pairs of shoes. In the morning, let us count them!", ("pose", "shoe", "plant", {"at": 0.4}), ("sfx", "knock", {"at": 0.7, "gain": 0.5}), ("set", "bench", "leather", 0.0, {"at": 2.8, "dur": 0.05}), ("pose", "shoe", "happy", {"at": 3.2}),
          ("pose", "wife", "happy", {"at": 3.4}), tail=0.3)
    for i in range(4):
        s.nar("%s! A %s pair of shoes." % (NUMBERS[i], PAIR_NAMES[i]), ("set", "bench", "pairs", float(i + 1), {"at": 0.1, "dur": 0.05}), ("pose", "shoe", "cheer", {"at": 0.0}), ("pose", "wife", "cheer", {"at": 0.1}),
              ("fx", "mark", BP[i], 425, {"at": 0.15, "dur": 60.0, "text": str(i + 1), "color": MARK4[i]}), ("sfx", "pop", {"at": 0.15}), ("fx", "sparkle", BP[i], 480, {"at": 0.15, "dur": 1.6, "r": 90}),
              tail=0.25 if i < 3 else 0.5)
    s.nar("Four pairs of shoes! The shoemaker and his wife were so happy, and so puzzled.", ("pose", "shoe", "think", {"at": 1.0}), ("pose", "wife", "think", {"at": 1.4}), tail=0.4)

    # ---------------------------------------------------------------- 4 who is helping us?
    s = t.scene("Who is helping?", "room", mood="sneaky", title="Who is our helper?")
    s.prop("bench", "bench", B_X, B_Y, B_K, leather=4.0, pairs=0.0)
    s.prop("ward", "wardrobe", 300, 662, 0.95)
    s.actor("shoe", "girl", 560, 676, 1.0, face=1, zy=656, **SHOEM)
    s.actor("wife", "girl", 700, 676, 0.95, face=-1, zy=656, **WIFE)
    s.say("wife", "Who is helping us every night?", ("pose", "wife", "think"), ("pose", "shoe", "idle"), ("fx", "mark", "wife", -105, {"at": 0.3, "dur": 2.2, "text": "?"}))
    s.say("shoe", "Maybe it is a kind fairy?", ("pose", "shoe", "think"), ("pose", "wife", "idle"), ("fx", "mark", "shoe", -105, {"at": 0.3, "dur": 2.2, "text": "?"}))
    s.say("wife", "Or maybe it is a clever little mouse!", ("pose", "wife", "laugh"), ("pose", "shoe", "idle"), ("hop", "wife", {"at": "50%"}))
    s.say("shoe", "Let us stay up tonight, and see!", ("pose", "shoe", "happy"), ("pose", "wife", "idle"), ("hop", "shoe", {"at": "50%"}))
    s.say("wife", "Good idea! Let us hide behind the wardrobe, and watch.", ("pose", "wife", "happy"), ("pose", "shoe", "idle"), ("hop", "wife", {"at": "50%"}))
    s.nar("That night, they put out the leather. Then the shoemaker and his wife hid, and they waited, and they waited.", ("pose", "shoe", "sly", {"at": 1.0}), ("pose", "wife", "sly", {"at": 1.0}),
          ("walk", "shoe", 230, 676, {"at": 1.4, "speed": 190, "pose": "walk"}), ("walk", "wife", 370, 676, {"at": 2.2, "speed": 190, "pose": "walk"}),
          ("face", "shoe", 1, {"at": 4.4}), ("face", "wife", 1, {"at": 4.4}), ("pose", "shoe", "sly", {"at": 4.4}), ("pose", "wife", "sly", {"at": 4.4}), tail=0.3)
    s.nar("Who do you think is coming? Let us wait and see!", ("pose", "shoe", "think", {"at": 0.2}), ("pose", "wife", "think", {"at": 0.2}),
          ("fx", "mark", "shoe", -105, {"at": 1.4, "dur": 2.4, "text": "?"}), ("fx", "mark", "wife", -105, {"at": 1.7, "dur": 2.1, "text": "?"}), tail=0.3)

    # ---------------------------------------------------------------- 5 at midnight: two tiny elves
    s = t.scene("At midnight", "room_night", mood="sneaky", title="Two tiny elves")
    s.prop("bench", "bench", B_X, B_Y, B_K, leather=4.0, pairs=0.0)
    s.prop("ward", "wardrobe", 300, 662, 0.95)
    s.actor("shoe", "girl", 230, 676, 1.0, face=1, zy=656, **SHOEM)
    s.actor("wife", "girl", 370, 676, 0.95, face=1, zy=656, **WIFE)
    s.actor("e1", "girl", 1500, 700, EK, face=-1, zy=900, hold="hammer", **ELF_RAGS1)
    s.actor("e2", "girl", 1640, 700, EK, face=-1, zy=900, hold="needle", **ELF_RAGS2)
    s.nar("At midnight, the room was dark and quiet.", ("pose", "shoe", "sly"), ("pose", "wife", "sly"), ("sfx", "bong", {"at": 0.3, "gain": 0.8}), ("fx", "sparkle", 1000, 300, {"at": 1.4, "dur": 3.0, "r": 200}))
    s.nar("Then, the door creaked open. And two tiny elves tiptoed in!", ("sfx", "creak", {"at": 0.4, "gain": 0.6}), ("walk", "e1", 1080, 700, {"at": 1.6, "speed": 120, "pose": "walk"}),
          ("walk", "e2", 1210, 700, {"at": 1.8, "speed": 120, "pose": "walk"}), ("fx", "mark", "shoe", -105, {"at": 2.6, "dur": 2.2, "text": "!"}), ("fx", "mark", "wife", -105, {"at": 2.8, "dur": 2.0, "text": "!"}))
    s.nar("One elf! Two elves! They had no shoes, and their clothes were old and torn.", ("fx", "mark", "e1", -90, {"at": 0.5, "dur": 5.4, "text": "1", "color": MARK4[0]}), ("sfx", "pop", {"at": 0.5}),
          ("fx", "mark", "e2", -90, {"at": 1.2, "dur": 4.7, "text": "2", "color": MARK4[1]}), ("sfx", "pop", {"at": 1.2}), ("pose", "e1", "sad", {"at": 2.6}), ("pose", "e2", "sad", {"at": 2.6}))
    s.nar("They hopped up onto the bench, and they got to work.", ("move", "e1", ELF_MOUNT[0][0], ELF_MOUNT[0][1], {"at": 0.7, "dur": 0.6, "pose": "jump"}), ("hop", "e1", {"at": 0.9}),
          ("move", "e2", ELF_MOUNT[1][0], ELF_MOUNT[1][1], {"at": 1.3, "dur": 0.6, "pose": "jump"}), ("hop", "e2", {"at": 1.5}), ("pose", "e1", "happy", {"at": 2.2}), ("pose", "e2", "happy", {"at": 2.2}),
          ("face", "e1", 1, {"at": 1.4}), ("face", "e2", -1, {"at": 1.9}), tail=0.2)
    for rnd in range(4):
        s.say("e1", "Tap, tap, tap!", ("pose", "e1", "knock"), ("pose", "e2", "idle"), ("sfx", "knock", {"at": "15%", "gain": 0.6}), ("sfx", "knock", {"at": "45%", "gain": 0.6}), ("sfx", "knock", {"at": "75%", "gain": 0.6}))
        s.say("e2", "Stitch, stitch, stitch!", ("pose", "e2", "stitch"), ("pose", "e1", "idle"), ("sfx", "pop", {"at": "15%", "gain": 0.4}), ("sfx", "pop", {"at": "45%", "gain": 0.4}), ("sfx", "pop", {"at": "75%", "gain": 0.4}),
              ("set", "bench", "leather", 3.0 - rnd, {"at": "95%", "dur": 0.05}), ("set", "bench", "pairs", float(rnd + 1), {"at": "95%", "dur": 0.05}),
              ("fx", "sparkle", BP[rnd], 480, {"at": "95%", "dur": 2.5, "r": 120}), ("sfx", "tada", {"at": "95%", "gain": 0.7}))
    s.nar("Soon, all four pairs of shoes were finished!", ("pose", "e1", "cheer"), ("pose", "e2", "cheer"), ("hop", "e1", {"at": 0.3}), ("hop", "e2", {"at": 0.5}), ("fx", "sparkle", 960, 440, {"at": 0.3, "dur": 3.0, "r": 280}))
    s.nar("The elves danced all around the bench. Then they hopped away, quick as a wink.", ("pose", "e1", "dance", {"at": 0.2}), ("pose", "e2", "dance", {"at": 0.2}), ("fx", "notes", "e1", -60, {"at": 0.4, "dur": 3.0}),
          ("move", "e1", 1100, 700, {"at": 3.0, "dur": 0.5, "pose": "jump"}), ("move", "e2", 1220, 700, {"at": 3.2, "dur": 0.5, "pose": "jump"}),
          ("walk", "e1", 1500, 700, {"at": 3.6, "speed": 260, "pose": "run"}), ("walk", "e2", 1640, 700, {"at": 3.8, "speed": 260, "pose": "run"}), tail=0.2)
    s.say("wife", "Oh, my! Two tiny elves! They worked so hard, just for us!", ("pose", "wife", "happy"), ("pose", "shoe", "surprised"), ("hop", "wife", {"at": "30%"}))

    # ---------------------------------------------------------------- 6 a thank-you gift
    s = t.scene("A gift", "room", mood="happy", title="A thank-you gift")
    s.prop("bench", "bench", B_X, B_Y, B_K, leather=0.0, pairs=0.0, gifts=0.0, gifts2=0.0)
    s.actor("shoe", "girl", 540, 676, 1.0, face=1, **SHOEM)
    s.actor("wife", "girl", 330, 676, 0.95, face=1, hold="needle", **WIFE)
    s.say("wife", "Those little elves have no shoes, and their clothes are old and torn. They must be so cold!", ("pose", "wife", "sad"), ("pose", "shoe", "sad"))
    s.say("shoe", "Let us make them some new clothes, to say thank you!", ("pose", "shoe", "cheer"), ("pose", "wife", "happy"), ("hop", "shoe", {"at": "50%"}), ("fx", "hearts", "shoe", 0, {"at": "40%", "dur": 3.0}))
    s.nar("So the wife sewed, and sewed, and sewed. And the shoemaker made some tiny boots.", ("pose", "wife", "stitch", {"at": 0.3}), ("hold", "shoe", "hammer", {"at": 0.3}), ("pose", "shoe", "knock", {"at": 0.3}),
          ("sfx", "knock", {"at": 0.8, "gain": 0.45}), ("sfx", "knock", {"at": 1.4, "gain": 0.45}), ("sfx", "knock", {"at": 2.0, "gain": 0.45}), ("fx", "notes", "wife", -80, {"at": 0.6, "dur": 4.0}), tail=0.3)
    s.nar("Let us count the new clothes!", ("pose", "wife", "happy", {"at": 0.2}), ("pose", "shoe", "happy", {"at": 0.2}), ("hold", "shoe", None, {"at": 0.2}), ("hold", "wife", None, {"at": 0.2}))
    for i in range(4):
        s.nar(GIFT_LINES[i], ("set", "bench", "gifts", float(i + 1), {"at": 0.1, "dur": 0.05}), ("pose", "shoe", "cheer", {"at": 0.0}), ("pose", "wife", "cheer", {"at": 0.1}),
              ("fx", "mark", BP[i], 425, {"at": 0.15, "dur": 60.0, "text": str(i + 1), "color": MARK4[i]}), ("sfx", "pop", {"at": 0.15}), ("fx", "sparkle", BP[i], 480, {"at": 0.15, "dur": 1.6, "r": 90}),
              tail=0.25 if i < 3 else 0.4)
    s.nar("And they made a second set, so that both elves could have new clothes.", ("set", "bench", "gifts2", 1.0, {"at": 0.4, "dur": 0.05}), ("fx", "sparkle", 960, 470, {"at": 0.4, "dur": 3.0, "r": 280}),
          ("sfx", "sparkle", {"at": 0.4}), ("pose", "shoe", "proud", {"at": 0.6}), ("pose", "wife", "proud", {"at": 0.6}), tail=0.4)

    # ---------------------------------------------------------------- 7 the elves find their new clothes
    s = t.scene("A happy surprise", "room_night", mood="happy", title="A happy surprise")
    s.prop("bench", "bench", B_X, B_Y, B_K, leather=0.0, pairs=0.0, gifts=4.0, gifts2=1.0)
    s.prop("ward", "wardrobe", 300, 662, 0.95)
    s.actor("shoe", "girl", 230, 676, 1.0, face=1, zy=656, **SHOEM)
    s.actor("wife", "girl", 370, 676, 0.95, face=1, zy=656, **WIFE)
    s.actor("e1", "girl", 1500, 700, EK, face=-1, zy=900, hold="hammer", **ELF_RAGS1)
    s.actor("e2", "girl", 1640, 700, EK, face=-1, zy=900, hold="needle", **ELF_RAGS2)
    s.actor("e1n", "girl", ELF_MOUNT[0][0], ELF_MOUNT[0][1], EK, face=1, zy=900, show=False, **ELF_NEW1)
    s.actor("e2n", "girl", ELF_MOUNT[1][0], ELF_MOUNT[1][1], EK, face=-1, zy=900, show=False, **ELF_NEW2)
    s.nar("That night, they put the tiny clothes on the bench, instead of the leather. Then they hid, and they watched.", ("pose", "shoe", "sly"), ("pose", "wife", "sly"), ("sfx", "bong", {"at": 4.2, "gain": 0.8}), tail=0.2)
    s.nar("At midnight, the two elves tiptoed in. And they saw the bench!", ("walk", "e1", 1080, 700, {"at": 0.6, "speed": 130, "pose": "walk"}), ("walk", "e2", 1210, 700, {"at": 0.8, "speed": 130, "pose": "walk"}),
          ("pose", "e1", "surprised", {"at": 3.2}), ("pose", "e2", "surprised", {"at": 3.2}), ("fx", "mark", "e1", -90, {"at": 3.2, "dur": 2.0, "text": "!"}), ("fx", "mark", "e2", -90, {"at": 3.4, "dur": 2.0, "text": "!"}))
    s.nar("The elves hopped up onto the bench.", ("move", "e1", ELF_MOUNT[0][0], ELF_MOUNT[0][1], {"at": 0.3, "dur": 0.6, "pose": "jump"}), ("hop", "e1", {"at": 0.5}),
          ("move", "e2", ELF_MOUNT[1][0], ELF_MOUNT[1][1], {"at": 0.8, "dur": 0.6, "pose": "jump"}), ("hop", "e2", {"at": 1.0}), ("face", "e1", 1, {"at": 0.9}), ("face", "e2", -1, {"at": 1.4}), tail=0.2)
    s.say("e1", "Look! New clothes! Are they for us?", ("pose", "e1", "surprised"), ("pose", "e2", "idle"), ("hold", "e1", None, {"at": 0.1}), ("hop", "e1", {"at": "50%"}))
    s.say("e2", "They are so pretty! Let us put them on!", ("pose", "e2", "cheer"), ("pose", "e1", "cheer", {"at": "40%"}), ("hold", "e2", None, {"at": 0.1}), ("hop", "e2", {"at": "40%"}))
    s.nar("The elves put on their new clothes. And poof! They looked so fine!",
          ("fx", "poof", "e1", 40, {"at": 0.6, "dur": 1.1, "sfx": "tada", "r": 110}), ("hide", "e1", {"at": 0.9}), ("show", "e1n", {"at": 0.9}),
          ("fx", "poof", "e2", 40, {"at": 0.9, "dur": 1.1, "r": 110}), ("hide", "e2", {"at": 1.2}), ("show", "e2n", {"at": 1.2}),
          ("set", "bench", "gifts", 0.0, {"at": 0.9, "dur": 0.05}), ("set", "bench", "gifts2", 0.0, {"at": 0.9, "dur": 0.05}),
          ("pose", "e1n", "proud", {"at": 1.6}), ("pose", "e2n", "proud", {"at": 1.8}), ("fx", "sparkle", 860, 440, {"at": 1.0, "dur": 3.0, "r": 240}), tail=0.3)
    s.say("e1n", "Now we are dressed so fine! Why should we work any more?", ("pose", "e1n", "happy"), ("pose", "e2n", "laugh"), voice="e1")
    s.nar("The elves laughed, and they danced, and they danced!", ("pose", "e1n", "dance", {"at": 0.2}), ("pose", "e2n", "dance", {"at": 0.2}), ("fx", "notes", "e1n", -60, {"at": 0.4, "dur": 3.5}),
          ("fx", "hearts", "e2n", -20, {"at": 1.4, "dur": 3.0}), ("sfx", "cheer", {"at": 0.4, "gain": 0.5}), tail=0.3)
    s.say("e2n", "Thank you, kind shoemaker and kind wife!", ("pose", "e2n", "wave"), ("pose", "e1n", "wave"), voice="e2")
    s.nar("Then they hopped out of the door, and the elves were never seen again.", ("move", "e1n", 1100, 700, {"at": 0.4, "dur": 0.5, "pose": "jump"}), ("move", "e2n", 1220, 700, {"at": 0.6, "dur": 0.5, "pose": "jump"}),
          ("walk", "e1n", 1500, 700, {"at": 1.0, "speed": 240, "pose": "run"}), ("walk", "e2n", 1640, 700, {"at": 1.2, "speed": 240, "pose": "run"}),
          ("pose", "shoe", "wave", {"at": 1.2}), ("pose", "wife", "wave", {"at": 1.2}), tail=0.3)
    s.say("wife", "Goodbye, little elves! Thank you for everything!", ("pose", "wife", "wave"), ("pose", "shoe", "wave"), ("fx", "hearts", "wife", 0, {"at": "40%", "dur": 3.0}))

    # ---------------------------------------------------------------- 8 happily ever after
    s = t.scene("Happily ever after", "room", mood="triumph", title="Happily ever after")
    s.prop("bench", "bench", B_X, B_Y, B_K, pairs=4.0)
    s.actor("shoe", "girl", 520, 676, 1.0, face=1, **SHOEM)
    s.actor("wife", "girl", 380, 676, 0.95, face=1, **WIFE)
    s.actor("lady", "girl", 1600, 690, 0.95, face=-1, **LADY)
    s.actor("lord", "girl", 1760, 690, 0.95, face=-1, **LORD)
    s.nar("The elves never came back. But the shoemaker and his wife were never poor again.", ("pose", "shoe", "happy", {"at": 0.3}), ("pose", "wife", "happy", {"at": 0.3}),
          ("walk", "lady", 1000, 690, {"at": 1.0, "speed": 250, "pose": "walk"}), ("walk", "lord", 1130, 690, {"at": 1.4, "speed": 250, "pose": "walk"}), ("fx", "sparkle", 960, 470, {"at": 1.5, "dur": 4.0, "r": 300}))
    s.nar("Every day, people came to buy their lovely shoes. And they all lived happily ever after.", ("pose", "shoe", "cheer", {"at": 0.6}), ("pose", "wife", "cheer", {"at": 0.6}), ("pose", "lady", "happy", {"at": 0.8}),
          ("pose", "lord", "happy", {"at": 0.8}), ("hop", "shoe", {"at": 1.2}), ("hop", "wife", {"at": 1.5}), ("fx", "confetti", 0, 0, {"at": 0.6, "dur": 60.0}), ("fx", "hearts", "wife", 0, {"at": 2.0, "dur": 4.0}), tail=0.8)

    _outro(t, "Remember, little ones: when someone is kind to you, say thank you, and be kind back!", caption="Say thank you, and be kind!")
    return t


# ================================================================================================ the princess and the pea
PP_PRINCE = dict(prince="#2FA7A0", hair="#5A3A22", hat_kind="crown")                                    # the prince, in a teal coat
PP_KING = dict(prince="#B8332D", hair="#E4E4EC", beard="#EDEDF5", hat_kind="crown")                     # the king: a red coat, a white beard and a crown
PP_QUEEN = dict(gown="#E86A9A", hair="#8A5A2B", shoe="#7A2E4E", hat_kind="crown")                       # the queen, in a pink gown
PP_GIRL = dict(gown="#9CC7F0", hair="#C9812E", shoe="#5A7FB0")                                          # the girl in the storm: a blue gown, and no crown
PP_PRINCESSES = [dict(gown="#FF8FB0", hair="#3B2A22", shoe="#C9456B", hat_kind="crown"),                # three other princesses: pink, yellow and purple
                 dict(gown="#FFD21F", hair="#C8452B", shoe="#B8860B", hat_kind="crown"),
                 dict(gown="#8C6BC8", hair="#2B2330", shoe="#4A1C57", hat_kind="crown")]
PP_BRIDE = dict(gown="#FFFFFF", hair="#C9812E", shoe="#BFE6FF", hat_kind="crown")                       # ... and the wedding dress
PP_COLORS3 = ["pink", "yellow", "purple"]
PP_MARK3 = ["#E0457B", "#D9A400", "#7B4FBF"]                                                            # (darker colours of pink, yellow and purple: text on a white circle)
PP_RAINBOW = ["red", "orange", "yellow", "green", "blue", "purple", "pink"]
PP_MARK7 = ["#E2362F", "#E8700F", "#D9A400", "#2E9E3A", "#2F7FD8", "#7B4FBF", "#E0457B"]
PP_BED_X, PP_BED_Y, PP_BED_K = 860, 690, 0.95                                                           # the princess's bed
PP_MAT_Y = [PP_BED_Y + PP_BED_K * (-58 - 26 * (i + 0.5)) for i in range(7)]                             # the middle of each mattress, from the bottom up
PP_PEA_P = (PP_BED_X, PP_BED_Y + PP_BED_K * -67)                                                        # where the pea lies
PP_BED_TOP = PP_BED_Y + PP_BED_K * (-58 - 26 * 7)                                                       # the top of the pile of seven mattresses
PP_LADDER_B = (PP_BED_X - PP_BED_K * 264, PP_BED_Y)                                                     # the foot and the top of the ladder
PP_LADDER_T = (PP_BED_X - PP_BED_K * 202, PP_BED_TOP + 8)


def princess_pea(lang="en"):
    t = Tale("tale-princess-and-pea", "The Princess and the Pea | Fairy Tale Story for Kids | Bibi Buzz TV",
             "A prince wants to marry a real princess, but how can anyone tell? One stormy night, a girl knocks at the castle door... and the queen has a clever plan: "
             "ONE tiny green pea, and SEVEN soft mattresses! Count the mattresses from one to seven, learn the colors of the rainbow, count three princesses, and find out "
             "who can feel a little pea. Watch the classic fairy tale by Hans Christian Andersen, in a gentle, colorful animated story in simple English for toddlers "
             "and preschoolers.",
             TAGS + ["the princess and the pea", "princess and the pea story", "princess story", "hans christian andersen", "counting story", "counting to seven",
                     "rainbow colors for kids", "learn colors", "tell the truth"],
             {"nar": NAR, "prince": (GUY, "+2%", "+8Hz"), "king": (GUY, "-14%", "-24Hz"), "queen": (ARIA, "-6%", "-4Hz"), "prn": (ANA, "+0%", "+10Hz")}, lang=lang)
    t.bubble_tint = {"prince": "#DDF5F2", "king": "#FFE3E0", "queen": "#FFE3EE", "prn": "#E3F0FF"}
    t.cover = dict(bg="room", title=("THE PRINCESS", "AND THE PEA"), size=104, gap=102,
                   props=[("bed", "tall_bed", 640, 722, 1.18, dict(n=7.0, pea=1.0, glow=1.0, girl=1.0))],
                   actors=[("queen", "girl", 150, 708, 1.3, 1, "happy", dict(PP_QUEEN)), ("prince", "girl", 1130, 708, 1.3, -1, "happy", dict(PP_PRINCE))])
    _intro(t, ("THE PRINCESS", "AND THE PEA"), "Today's story is... The Princess and the Pea!")

    # ---------------------------------------------------------------- 1 a prince who wants a real princess
    s = t.scene("A prince's wish", "ballroom_day", mood="calm", title="A prince's wish")
    s.actor("prince", "girl", 500, 676, 1.0, face=1, **PP_PRINCE)
    s.actor("king", "girl", 1010, 676, 1.0, face=-1, **PP_KING)
    s.actor("queen", "girl", 1150, 676, 0.97, face=-1, **PP_QUEEN)
    s.nar("Once upon a time, there was a prince. He lived in a big castle with the king and the queen.", ("pose", "prince", "happy", {"at": 0.3}),
          ("fx", "sparkle", 640, 400, {"at": 0.6, "dur": 3.0, "r": 330}))
    s.say("prince", "I want to marry a real princess!", ("pose", "prince", "cheer"), ("hop", "prince", {"at": "50%"}), ("pose", "king", "idle"), ("pose", "queen", "idle"))
    s.nar("So the prince traveled all over the world to find one.", ("pose", "prince", "wave", {"at": 0.2}), ("pose", "king", "wave", {"at": 0.6}), ("pose", "queen", "wave", {"at": 0.6}),
          ("face", "prince", -1, {"at": 1.6}), ("walk", "prince", -250, 676, {"at": 1.8, "speed": 230, "pose": "walk"}), tail=0.3)

    # ---------------------------------------------------------------- 2 three princesses: pink, yellow, purple
    s = t.scene("A royal search", "meadow_open", mood="happy", title="Looking for a princess")
    s.actor("prince", "girl", -200, 676, 1.0, face=1, **PP_PRINCE)
    for i, x in enumerate((1560, 1560, 1560)):
        s.actor("pr%d" % (i + 1), "girl", x, 676, 0.95, face=-1, **PP_PRINCESSES[i])
    s.nar("He walked over green hills, and he sailed across the sea. He looked everywhere!", ("walk", "prince", 300, 676, {"fit": True, "pose": "walk"}), ("pose", "prince", "think", {"at": 5.0}), tail=0.2)
    for i, (x, word) in enumerate(((600, "pink"), (860, "yellow"), (1120, "purple"))):
        s.nar("%s a princess in a %s gown. %s!" % (("He met", "Then he met", "And then he met")[i], word, NUMBERS[i]), ("walk", "pr%d" % (i + 1), x, 676, {"at": 0.2, "speed": 300, "pose": "walk"}),
              ("fx", "mark", "pr%d" % (i + 1), -110, {"at": 3.0 + 0.1 * i, "dur": 3.0, "text": str(i + 1), "color": PP_MARK3[i]}), ("sfx", "pop", {"at": 3.0 + 0.1 * i}),
              ("pose", "pr%d" % (i + 1), "curtsy", {"at": 2.9 + 0.1 * i}), ("pose", "prince", "happy", {"at": 2.9}), tail=0.3)
    s.nar("Three princesses! But the prince was not sure about any of them. So he said goodbye, and he went back home.", ("pose", "prince", "think", {"at": 0.4}),
          ("pose", "pr1", "wave", {"at": 3.4}), ("pose", "pr2", "wave", {"at": 3.4}), ("pose", "pr3", "wave", {"at": 3.4}), tail=0.3)

    # ---------------------------------------------------------------- 3 a sad prince at home
    s = t.scene("A sad prince", "ballroom_day", mood="sad", title="A sad prince")
    s.actor("prince", "girl", 560, 676, 1.0, face=1, **PP_PRINCE)
    s.actor("king", "girl", 1010, 676, 1.0, face=-1, **PP_KING)
    s.actor("queen", "girl", 1150, 676, 0.97, face=-1, **PP_QUEEN)
    s.nar("The prince came home. He was very sad.", ("pose", "prince", "sad", {"at": 0.3}))
    s.say("queen", "Do not be sad, my dear. One day, you will find a real princess.", ("pose", "queen", "happy"), ("pose", "king", "idle"), ("fx", "hearts", "queen", 0, {"at": "50%", "dur": 3.0}))
    s.say("king", "Yes, my son. We must be patient.", ("pose", "king", "happy"), ("pose", "queen", "idle"), ("pose", "prince", "sad"))

    # ---------------------------------------------------------------- 4 the storm
    s = t.scene("A stormy night", "storm_castle", mood="tense", title="A stormy night")
    s.actor("prn", "girl", -160, 690, 0.58, face=1, **PP_GIRL)
    s.nar("One night, there was a terrible storm.", ("fx", "rain", 0, 0, {"at": 0.0, "dur": 90.0}), ("sfx", "rain", {"at": 0.0}), ("sfx", "wind", {"at": 0.3, "gain": 0.5}), tail=0.2)
    s.nar("Whoosh, said the wind! Splash, splash, said the rain! And BOOM, said the thunder!", ("sfx", "wind", {"at": 0.2, "gain": 0.6}), ("sfx", "splash", {"at": 1.7, "gain": 0.4}),
          ("sfx", "splash", {"at": 2.2, "gain": 0.4}), ("fx", "lightning", 0, 0, {"at": 3.9, "dur": 1.0, "bx": 300}), ("sfx", "thunder", {"at": 4.0}),
          ("fx", "lightning", 0, 0, {"at": 5.6, "dur": 1.0, "bx": 980}), ("sfx", "thunder", {"at": 5.7, "gain": 0.8}),
          ("sfx", "rain", {"at": 5.3}), tail=0.3)                      # the 9 s rain sounds overlap, so the storm never goes quiet (62 s .. scene end)
    s.nar("Then, through the rain, a girl came walking up to the castle.", ("walk", "prn", 560, 690, {"at": 0.4, "speed": 150, "pose": "walk"}),
          ("walk", "prn", 640, 650, {"at": 3.3, "speed": 150, "pose": "walk"}), ("sfx", "rain", {"at": 5.6}), tail=0.2)
    s.nar("She went up the steps, and she knocked on the big door. Knock, knock, knock!", ("move", "prn", 640, 484, {"at": 0.2, "dur": 2.2, "pose": "walk"}), ("pose", "prn", "knock", {"at": 2.6}),
          ("sfx", "knock", {"at": 3.0}), ("sfx", "knock", {"at": 3.5}), ("sfx", "knock", {"at": 4.0}), tail=0.3)
    s.nar("Who could be out in such a storm?", ("fx", "mark", 640, 340, {"at": 0.4, "dur": 2.4, "text": "?"}), ("fx", "lightning", 0, 0, {"at": 1.2, "dur": 1.0, "bx": 160}), ("sfx", "thunder", {"at": 1.4, "gain": 0.6}), tail=0.3)

    # ---------------------------------------------------------------- 5 a guest at the door
    s = t.scene("A guest in the storm", "ballroom", mood="calm", title="A guest in the storm")
    s.actor("prince", "girl", 330, 676, 1.0, face=1, **PP_PRINCE)
    s.actor("queen", "girl", 520, 676, 0.97, face=1, **PP_QUEEN)
    s.actor("king", "girl", 760, 676, 1.0, face=1, **PP_KING)
    s.actor("prn", "girl", 1560, 676, 1.0, face=-1, **PP_GIRL)
    s.nar("Inside the castle, everybody heard the knock. The old king went to open the big door.", ("pose", "king", "surprised", {"at": 0.4}), ("pose", "queen", "surprised", {"at": 0.6}),
          ("walk", "king", 960, 676, {"at": 2.2, "speed": 150, "pose": "walk"}), ("sfx", "creak", {"at": 4.2, "gain": 0.6}), tail=0.2)
    s.nar("And there stood a girl. Her hair was dripping wet, and her shoes were full of water!", ("walk", "prn", 1140, 676, {"at": 0.3, "speed": 150, "pose": "walk"}), ("pose", "prn", "sad", {"at": 2.6}),
          ("fx", "sweat", "prn", -140, {"at": 0.5, "dur": 60.0}), ("sfx", "splash", {"at": 3.4, "gain": 0.5}), tail=0.2)
    s.say("prn", "Hello! I am a princess. I got lost in the storm. May I come in?", ("pose", "prn", "talk"), ("pose", "king", "idle"), ("pose", "queen", "idle"))
    s.say("king", "Of course! Come in, come in, and get warm.", ("pose", "king", "happy"), ("walk", "prn", 1100, 676, {"at": "40%", "speed": 140, "pose": "walk"}), ("hop", "king", {"at": "60%"}))
    s.nar("The queen gave her a warm towel, and the king gave her a bowl of hot soup. Everybody was kind to the girl.", ("pose", "queen", "happy", {"at": 0.3}), ("pose", "prn", "happy", {"at": 1.0}),
          ("fx", "hearts", "prn", -150, {"at": 1.4, "dur": 3.5}), tail=0.3)
    s.nar("But was she a real princess? The queen had a secret plan. She would find out!", ("pose", "queen", "sly", {"at": 0.4}), ("fx", "mark", "queen", -105, {"at": 0.6, "dur": 2.6, "text": "?"}),
          ("pose", "prince", "think", {"at": 0.8}), tail=0.3)

    # ---------------------------------------------------------------- 6 the queen's plan: a pea
    s = t.scene("The queen's plan", "room", mood="sneaky", title="The queen's plan")
    s.prop("bed", "tall_bed", PP_BED_X, PP_BED_Y, PP_BED_K, n=0.0, pea=0.0)
    s.actor("queen", "girl", -200, 676, 0.97, face=1, **PP_QUEEN)
    s.nar("The queen went to the guest bedroom. She carried one tiny green pea.", ("walk", "queen", 300, 676, {"fit": True, "pose": "walk"}), ("pose", "queen", "sly", {"at": 2.6}), tail=0.2)
    s.say("queen", "I will put this little pea on the bed. It is so, so small.", ("pose", "queen", "sly"), ("walk", "queen", 400, 676, {"at": 0.4, "dur": 1.6, "pose": "walk"}),
          ("set", "bed", "pea", 1.0, {"at": "60%", "dur": 0.05}), ("fx", "sparkle", PP_PEA_P[0], PP_PEA_P[1], {"at": "60%", "dur": 2.4, "r": 90}), ("sfx", "pop", {"at": "60%"}),
          ("fx", "mark", PP_PEA_P[0], PP_PEA_P[1] - 70, {"at": "62%", "dur": 2.6, "text": "1", "color": "#2E9E3A"}))

    # ---------------------------------------------------------------- 7 seven mattresses: count the colours of the rainbow
    s = t.scene("Seven mattresses", "room", mood="happy", title="Seven rainbow mattresses")
    s.prop("bed", "tall_bed", PP_BED_X, PP_BED_Y, PP_BED_K, n=0.0, pea=1.0)
    s.actor("queen", "girl", 400, 676, 0.97, face=1, **PP_QUEEN)
    s.nar("Then the queen piled soft mattresses on top of the pea. Let us count them!", ("pose", "queen", "happy", {"at": 0.3}), ("hop", "queen", {"at": 1.0}), tail=0.2)
    for i in range(7):
        s.nar("%s! %s %s mattress." % (NUMBERS[i], "An" if PP_RAINBOW[i][0] in "aeiou" else "A", PP_RAINBOW[i]), ("pose", "queen", "cheer", {"at": 0.0}), ("set", "bed", "n", float(i + 1), {"at": 0.05, "dur": 0.5}),
              ("fx", "mark", 1090, PP_MAT_Y[i], {"at": 0.55, "dur": 2.0, "text": str(i + 1), "color": PP_MARK7[i]}), ("sfx", "thud", {"at": 0.5, "gain": 0.5}), ("sfx", "pop", {"at": 0.6}),
              ("fx", "sparkle", PP_BED_X, PP_MAT_Y[i], {"at": 0.55, "dur": 1.4, "r": 130}), tail=0.2 if i < 6 else 0.4)
    s.nar("Let us count them again! One, two, three, four, five, six, seven!", ("pose", "queen", "cheer", {"at": 0.2}),
          *[("fx", "mark", 1090 + 70 * (i % 2), PP_MAT_Y[i], {"at": 0.35 + 0.62 * i, "dur": 0.85, "text": str(i + 1), "color": PP_MARK7[i]}) for i in range(7)],
          *[("sfx", "pop", {"at": 0.35 + 0.62 * i, "gain": 0.4}) for i in range(7)], tail=0.2)
    s.nar("Red, orange, yellow, green, blue, purple, and pink. What a beautiful rainbow of mattresses!", ("pose", "queen", "happy", {"at": 0.3}),
          *[("fx", "sparkle", PP_BED_X, PP_MAT_Y[i], {"at": 0.2 + 0.55 * i, "dur": 1.2, "r": 120}) for i in range(7)], ("sfx", "sparkle", {"at": 0.4}), ("sfx", "tada", {"at": 4.2, "gain": 0.5}), tail=0.3)
    s.nar("Seven soft mattresses, one on top of the other! The pile was so tall, it almost touched the ceiling.", ("pose", "queen", "proud", {"at": 0.4}), ("fx", "sparkle", PP_BED_X, PP_BED_TOP, {"at": 0.6, "dur": 3.0, "r": 260}), tail=0.3)
    s.say("queen", "Now the princess will need a ladder to get into bed.", ("pose", "queen", "happy"), ("set", "bed", "ladder", 1.0, {"at": "40%", "dur": 0.05}), ("sfx", "pop", {"at": "40%"}),
          ("fx", "sparkle", PP_LADDER_B[0], 560, {"at": "40%", "dur": 2.0, "r": 120}))

    # ---------------------------------------------------------------- 8 climbing up to sleep
    s = t.scene("Sleep tight", "room_night", mood="night", title="Sleep tight")
    s.prop("bed", "tall_bed", PP_BED_X, PP_BED_Y, PP_BED_K, n=7.0, pea=1.0, ladder=1.0)
    s.actor("queen", "girl", 330, 676, 0.97, face=1, **PP_QUEEN)
    s.actor("prn", "girl", 520, 676, 1.0, face=-1, zy=720, **PP_GIRL)
    s.say("queen", "Good night, dear princess. Sleep well!", ("pose", "queen", "wave"), ("pose", "prn", "idle"))
    s.say("prn", "Thank you! Good night!", ("pose", "prn", "wave"), ("pose", "queen", "idle"), ("face", "prn", 1, {"at": "70%"}))
    s.nar("The princess climbed up the ladder, step by step, all the way to the top.", ("walk", "prn", PP_LADDER_B[0], 690, {"at": 0.2, "speed": 150, "pose": "walk"}),
          ("move", "prn", PP_LADDER_T[0], PP_LADDER_T[1] + 16, {"at": 1.6, "dur": 3.0, "pose": "walk"}), ("pose", "queen", "wave", {"at": 4.6}), tail=0.2)
    s.nar("She lay down on the very top mattress, and she closed her eyes.", ("hide", "prn", {"at": 0.4}), ("set", "bed", "girl", 1.0, {"at": 0.4, "dur": 0.05}),
          ("fx", "zzz", PP_BED_X - 86, PP_BED_TOP - 40, {"at": 1.4, "dur": 60.0}), ("sfx", "snore", {"at": 1.8, "gain": 0.3}), ("walk", "queen", -150, 676, {"at": 1.0, "speed": 150, "pose": "walk"}), tail=0.4)

    # ---------------------------------------------------------------- 9 a restless night
    s = t.scene("A restless night", "room_night", mood="sneaky", title="A restless night")
    s.prop("bed", "tall_bed", PP_BED_X, PP_BED_Y, PP_BED_K, n=7.0, pea=1.0, ladder=1.0, girl=1.0)
    s.actor("prn", "girl", PP_BED_X - 96, PP_BED_TOP + 6, 0.9, face=1, zy=720, show=False, **PP_GIRL)
    s.nar("But the princess could not sleep. She turned this way, and she turned that way.", ("set", "bed", "toss", 1.0, {"at": 0.8, "dur": 0.05}), ("sfx", "creak", {"at": 1.4, "gain": 0.4}),
          ("sfx", "creak", {"at": 3.0, "gain": 0.4}), tail=0.2)
    s.nar("Something small and hard was under all those mattresses.", ("set", "bed", "glow", 1.0, {"at": 1.4, "dur": 0.6}), ("sfx", "sparkle", {"at": 1.4, "gain": 0.5}), tail=0.2)
    s.say("prn", "Ouch! Something hard is in my bed!", ("show", "prn", {"at": 0.0}), ("set", "bed", "girl", 0.0, {"at": 0.0, "dur": 0.05}), ("pose", "prn", "sit"))
    s.nar("All night long, she tossed and turned. And she hardly slept at all.", ("hide", "prn", {"at": 0.0}), ("set", "bed", "girl", 1.0, {"at": 0.0, "dur": 0.05}), ("set", "bed", "toss", 1.0, {"at": 0.0, "dur": 0.05}), tail=0.4)

    # ---------------------------------------------------------------- 10 good morning
    s = t.scene("Good morning", "room", mood="happy", title="Good morning")
    s.prop("bed", "tall_bed", PP_BED_X, PP_BED_Y, PP_BED_K, n=7.0, pea=1.0, ladder=1.0)
    s.actor("prince", "girl", 150, 676, 1.0, face=1, **PP_PRINCE)
    s.actor("king", "girl", 290, 676, 1.0, face=1, **PP_KING)
    s.actor("queen", "girl", 430, 676, 0.97, face=1, **PP_QUEEN)
    s.actor("prn", "girl", PP_LADDER_T[0], PP_LADDER_T[1] + 16, 1.0, face=-1, zy=720, **PP_GIRL)
    s.nar("In the morning, the princess climbed down the ladder, yawning a great big yawn.", ("pose", "prn", "tired"), ("sfx", "yawn", {"at": 0.4}), ("move", "prn", PP_LADDER_B[0], 690, {"at": 1.4, "dur": 2.4, "pose": "walk"}),
          ("walk", "prn", 640, 676, {"at": 4.0, "speed": 160, "pose": "walk"}), ("pose", "queen", "wave", {"at": 3.0}), tail=0.2)
    s.say("queen", "Good morning, dear! How did you sleep?", ("pose", "queen", "happy"), ("pose", "prn", "idle"), ("hop", "queen", {"at": "40%"}))
    s.say("prn", "Oh, not well at all! Something hard was in my bed, and I could hardly close my eyes.", ("pose", "prn", "sad"), ("pose", "queen", "idle"))
    s.nar("The queen smiled a big smile. Her plan had worked!", ("pose", "queen", "cheer", {"at": 0.3}), ("hop", "queen", {"at": 0.6}), ("fx", "sparkle", "queen", 0, {"at": 0.4, "dur": 3.0, "r": 160}), tail=0.2)
    s.say("queen", "Only a real princess could feel one tiny pea under seven mattresses!", ("pose", "queen", "proud"), ("set", "bed", "glow", 1.0, {"at": "30%", "dur": 0.6}),
          ("fx", "sparkle", PP_PEA_P[0], PP_PEA_P[1], {"at": "30%", "dur": 3.0, "r": 120}), ("sfx", "sparkle", {"at": "30%"}))
    s.say("king", "Hooray! She is a real princess!", ("pose", "king", "cheer"), ("pose", "queen", "happy"), ("hop", "king", {"at": "40%"}), ("fx", "confetti", 0, 0, {"at": "30%", "dur": 8.0}))
    s.say("prince", "Hooray! I have found my real princess!", ("pose", "prince", "cheer"), ("hop", "prince", {"at": "40%"}), ("pose", "king", "happy"), ("fx", "hearts", "prince", 0, {"at": "50%", "dur": 3.0}))

    # ---------------------------------------------------------------- 11 happily ever after
    s = t.scene("Happily ever after", "ballroom_day", mood="triumph", title="Happily ever after")
    s.prop("dome", "pea_dome", 1130, 690, 1.0)
    s.actor("prince", "girl", 560, 676, 1.0, face=1, **PP_PRINCE)
    s.actor("bride", "girl", 700, 676, 1.0, face=-1, **PP_BRIDE)
    s.actor("king", "girl", 330, 676, 1.0, face=1, **PP_KING)
    s.actor("queen", "girl", 190, 676, 0.97, face=1, **PP_QUEEN)
    s.nar("The prince and the princess got married, and the whole kingdom cheered.", ("pose", "prince", "happy", {"at": 0.3}), ("pose", "bride", "happy", {"at": 0.3}),
          ("pose", "king", "cheer", {"at": 0.6}), ("pose", "queen", "cheer", {"at": 0.6}), ("fx", "confetti", 0, 0, {"at": 0.5, "dur": 90.0}), ("fx", "hearts", "bride", 0, {"at": 1.4, "dur": 3.0}), tail=0.2)
    s.nar("They danced and danced all night long.", ("pose", "prince", "dance", {"at": 0.2}), ("pose", "bride", "dance", {"at": 0.2}), ("fx", "notes", "bride", -60, {"at": 0.4, "dur": 4.0}),
          ("pose", "king", "happy", {"at": 0.4}), ("pose", "queen", "happy", {"at": 0.4}), tail=0.3)
    s.nar("And the little green pea? The king and the queen put it in a museum, under a glass dome. You can still see it today!", ("fx", "sparkle", 1130, 520, {"at": 0.4, "dur": 4.0, "r": 200}),
          ("pose", "prince", "idle", {"at": 0.2}), ("pose", "bride", "idle", {"at": 0.2}), ("face", "prince", 1, {"at": 0.2}), ("face", "bride", 1, {"at": 0.2}), ("sfx", "ding", {"at": 0.6}), tail=0.3)
    s.nar("And they all lived happily ever after.", ("pose", "prince", "cheer", {"at": 0.3}), ("pose", "bride", "cheer", {"at": 0.3}), ("hop", "prince", {"at": 0.6}), ("hop", "bride", {"at": 0.8}), tail=0.8)

    _outro(t, "Remember, little ones: always tell the truth, and notice the little things!", caption="Always tell the truth!")
    return t


# ================================================================================================ the little red hen
RH_HEN = dict(feathers="#E4573D", apron="#FFFFFF")
RH_PIG = dict(outfit="#8C5BC8", hat_kind="cap", hat_color="#FFD21F")
RH_GOAT = dict(scarf="#3DB54A")
RH_CHICK = ("#FFD84A", "#FFE88A", "#FFC93C")
RH_FR = (("pig", "pig", RH_PIG), ("goat", "goat", RH_GOAT), ("hare", "hare", {}))             # the three friends who never help
RH_IDS = ("pig", "goat", "hare")
RH_MARK = ("#FF8A1F", "#3DB54A", "#3E8EDE", "#8C5BC8", "#E2362F")


def _rh_poses(ids, pose, **o):
    return [("pose", i, pose, dict(o)) if o else ("pose", i, pose) for i in ids]


def _rh_cast(s, hen_x, ck_xs, fr_xs, y=676, face=1, fr_face=None, hold=None, fr_y=None, fr_k=0.98):
    """The little red hen, her three chicks and her three friends (the friends look the other way unless fr_face says so)."""
    s.actor("hen", "hen", hen_x, y, 1.15, face=face, **dict(RH_HEN, **({"hold": hold} if hold else {})))
    for i, x in enumerate(ck_xs):
        s.actor("ck%d" % (i + 1), "chick", x, y + 18, 1.25, face=face, fur=RH_CHICK[i])
    for (aid, kind, st), x in zip(RH_FR, fr_xs):
        s.actor(aid, kind, x, fr_y or y, fr_k, face=fr_face or -face, **st)


def _rh_ask(s, question, answer, face=1, cam=860):
    """The hen asks for help, the pig, the goat and the hare each say "Not I!", so the little red hen does the job herself."""
    s.say("hen", question, ("face", "hen", face), ("pose", "hen", "talk"), ("fx", "mark", "hen", 0, {"at": "30%", "dur": 2.4, "text": "?"}), ("cam", cam, 390, 1.1, {"at": "75%", "dur": 1.4}), tail=0.3)
    for aid, pose in zip(RH_IDS, ("shrug", "sly", "laugh")):
        s.say(aid, "Not I!", ("pose", aid, pose), *_rh_poses([o for o in RH_IDS if o != aid], "sit"), ("pose", "hen", "sad"), tail=0.25)
    s.say("hen", answer, ("pose", "hen", "proud"), ("cam", 640, 360, 1.0, {"at": 0.0, "dur": 1.0}), ("hop", "hen", {"at": "55%"}), tail=0.3)


def little_red_hen(lang="en"):
    t = Tale("tale-little-red-hen", "The Little Red Hen | Fairy Tale Story for Kids | Bibi Buzz TV",
             "Who will help the little red hen plant the wheat? Not the pig! Not the goat! Not the hare! Watch this classic farm story and see how wheat becomes bread: plant it, "
             "cut it, take it to the mill, make the dough, and bake it. Count three little chicks, count the five steps from one to five, and find out why helping each other makes "
             "everything easier. A gentle, colorful animated story in simple English for toddlers and preschoolers.",
             TAGS + ["the little red hen", "little red hen story", "farm story", "teamwork story", "how bread is made", "counting story", "counting to five", "learn to help others",
                     "who will help me"],
             {"nar": NAR, "hen": (ARIA, "+2%", "+14Hz"), "pig": (GUY, "+6%", "+14Hz"), "goat": (GUY, "-2%", "+26Hz"), "hare": ("en-US-EricNeural", "+8%", "+14Hz")}, lang=lang)
    t.bubble_tint = {"hen": "#FFE3E0", "pig": "#FFE3EE", "goat": "#E3F5E3", "hare": "#FFF0DC"}
    t.cover = dict(bg="meadow_open", title=("THE LITTLE", "RED HEN"), size=104, gap=102,
                   props=[("wh", "wheat", 255, 706, 0.9, dict(grow=1.0)), ("mill", "mill", 1085, 690, 0.74, dict(turn=0.1))],
                   actors=[("hen", "hen", 640, 722, 1.5, 1, "happy", dict(RH_HEN, hold="loaf")), ("ck1", "chick", 450, 722, 1.5, 1, "cheer", dict(fur=RH_CHICK[0])),
                           ("ck2", "chick", 850, 728, 1.5, -1, "happy", dict(fur=RH_CHICK[1])), ("ck3", "chick", 935, 722, 1.35, -1, "cheer", dict(fur=RH_CHICK[2]))])
    _intro(t, ("THE LITTLE", "RED HEN"), "Today's story is... The Little Red Hen!")

    # ---------------------------------------------------------------- 1 a hen, three chicks and three friends
    s = t.scene("A little red hen", "meadow_open", mood="happy", title="A little red hen")
    _rh_cast(s, -200, (-420, -540, -660), (1560, 1690, 1820))
    s.nar("Once upon a time, there was a little red hen. She lived on a farm.", ("walk", "hen", 430, 676, {"fit": True}),
          *[("walk", "ck%d" % (i + 1), 310 - 95 * i, 694, {"at": 0.1 * i, "fit": True}) for i in range(3)], ("sfx", "cluck", {"at": 2.8}), ("pose", "hen", "happy", {"at": -0.6}))
    s.nar("She had three little chicks. One, two, three!", *[("hop", "ck%d" % (i + 1), {"at": -1.95 + 0.55 * i}) for i in range(3)],
          *[("fx", "mark", "ck%d" % (i + 1), -30, {"at": -2.0 + 0.55 * i, "dur": 2.0, "text": str(i + 1), "color": RH_MARK[i]}) for i in range(3)],
          *[("sfx", "peep", {"at": -2.0 + 0.55 * i, "gain": 0.35}) for i in range(3)], tail=0.35)
    s.nar("Her friends lived on the farm, too. There was a pig, a goat, and a hare.", *[("walk", aid, x, 676, {"at": 0.3 + 0.25 * i, "fit": True}) for i, (aid, x) in enumerate(zip(RH_IDS, (960, 1075, 1190)))],
          ("pose", "hen", "wave", {"at": 2.6}))
    s.nar("The little red hen worked hard all day long. But her friends liked to sit and rest.", ("hold", "hen", "broom", {"at": 0.0}), ("pose", "hen", "sweep", {"at": 0.4}),
          *_rh_poses(RH_IDS, "sit", at="58%"), ("fx", "zzz", "goat", 0, {"at": "80%", "dur": 6.0}), ("hop", "ck2", {"at": 2.4}), tail=0.5)

    # ---------------------------------------------------------------- 2 grains of wheat: who will help me plant them?
    s = t.scene("Grains of wheat", "meadow_open", mood="happy", title="Some grains of wheat")
    s.prop("wh", "wheat", 700, 664, 0.95, grow=0.0)
    _rh_cast(s, 430, (310, 220, 130), (950, 1060, 1170))
    s.nar("One sunny morning, the little red hen found some grains of wheat.", *_rh_poses(RH_IDS, "sit"), ("pose", "hen", "surprised", {"at": 1.4}),
          ("fx", "sparkle", 700, 640, {"at": 1.4, "dur": 3.0, "r": 160}), ("fx", "mark", "hen", 0, {"at": 1.6, "dur": 2.0, "text": "!"}), ("sfx", "cluck", {"at": 1.4}))
    _rh_ask(s, "Who will help me plant the wheat?", "Then I will plant it myself!")
    s.nar("So the little red hen planted the wheat, one grain at a time. And her three little chicks helped her.", ("walk", "hen", 570, 676, {"at": 0.2, "speed": 160}),
          ("pose", "hen", "plant", {"at": 1.4}), ("fx", "dust", 640, 690, {"at": 2.0, "dur": 1.0, "size": 0.7}), ("fx", "dust", 760, 690, {"at": 3.2, "dur": 1.0, "size": 0.7}),
          *[("walk", "ck%d" % (i + 1), 640 + 95 * i, 702, {"at": 0.3 + 0.2 * i, "speed": 190}) for i in range(3)], *[("pose", "ck%d" % (i + 1), "plant", {"at": 2.2 + 0.2 * i}) for i in range(3)],
          ("set", "wh", "grow", 0.14, {"at": 3.4, "dur": 2.4}), tail=0.4)

    # ---------------------------------------------------------------- 3 the sun shines, the rain falls, the wheat grows
    s = t.scene("The wheat grows", "meadow_open", mood="calm", title="The wheat grows")
    s.prop("wh", "wheat", 700, 664, 0.95, grow=0.14)
    _rh_cast(s, 470, (360, 270, 180), (950, 1060, 1170))
    s.nar("The sun shone, and the rain fell.", ("pose", "hen", "happy", {"at": 0.3}), *_rh_poses(RH_IDS, "nap"), ("fx", "glow", 1010, 110, {"at": 0.1, "dur": 1.2, "r": 150}),
          ("fx", "rain", 0, 0, {"at": 1.2, "dur": 2.6, "power": 0.5}), ("sfx", "rain", {"at": 1.2, "gain": 0.5}))
    s.nar("And the little wheat grew, and grew, and grew.", ("set", "wh", "grow", 0.62, {"at": 0.3, "dur": 3.8}), ("fx", "sparkle", 700, 520, {"at": 0.4, "dur": 4.0, "r": 220}),
          ("sfx", "whoosh", {"at": 0.4, "gain": 0.4}), ("pose", "hen", "cheer", {"at": 2.0}))
    s.nar("Soon, the wheat was tall and golden. It was ready to cut!", ("set", "wh", "grow", 1.0, {"at": 0.2, "dur": 3.0}), ("fx", "sparkle", 700, 460, {"at": 0.3, "dur": 3.5, "r": 260}),
          ("hop", "hen", {"at": 3.0}), *[("hop", "ck%d" % (i + 1), {"at": 3.2 + 0.25 * i}) for i in range(3)], ("sfx", "tada", {"at": 3.0, "gain": 0.35}), tail=0.5)

    # ---------------------------------------------------------------- 4 who will help me cut the wheat?
    s = t.scene("Time to cut", "meadow_open", mood="happy", title="Time to cut the wheat")
    s.prop("wh", "wheat", 700, 664, 0.95, grow=1.0)
    _rh_cast(s, 440, (330, 240, 150), (960, 1070, 1180), hold="sickle")
    s.nar("Now the wheat was ready to cut.", *_rh_poses(RH_IDS, "sit"), ("pose", "hen", "happy", {"at": 0.3}))
    _rh_ask(s, "Who will help me cut the wheat?", "Then I will cut it myself!")
    s.nar("Snip, snip, snip! The little red hen cut all the wheat. And her chicks helped her tie it up.", ("walk", "hen", 540, 676, {"at": 0.2, "speed": 150}),
          ("pose", "hen", "stitch", {"at": 1.6}), *[("sfx", "whoosh", {"at": 2.0 + 0.6 * i, "gain": 0.45}) for i in range(3)], ("set", "wh", "cut", 1.0, {"at": 2.0, "dur": 3.0}),
          *[("hop", "ck%d" % (i + 1), {"at": 3.6 + 0.3 * i}) for i in range(3)], tail=0.4)
    s.nar("Then she picked up the wheat, and she carried it away.", ("hold", "hen", None, {"at": 0.0}), ("walk", "hen", 900, 676, {"at": 0.2, "speed": 150}), ("pose", "hen", "happy", {"at": 2.6}),
          ("hold", "hen", "sheaf", {"at": 2.4}), ("set", "wh", "sheaf", 0.0, {"at": 2.4, "dur": 0.1}), ("fx", "sparkle", 920, 560, {"at": 2.4, "dur": 2.0, "r": 110}), ("sfx", "pop", {"at": 2.4}), tail=0.4)

    # ---------------------------------------------------------------- 5 who will help me take it to the mill?
    s = t.scene("To the mill", "meadow", mood="happy", title="To the mill")
    s.prop("mill", "mill", 1040, 648, 0.95, spin=0.0)
    _rh_cast(s, 560, (460, 370, 280), (150, 260, 370), face=1, fr_face=1, hold="sheaf", fr_y=616, fr_k=0.92)
    s.nar("Next, the wheat had to be made into flour. But the mill was far away.", *_rh_poses(RH_IDS, "sit"), ("pose", "hen", "think", {"at": 0.6}))
    _rh_ask(s, "Who will help me take the wheat to the mill?", "Then I will take it myself!", face=-1, cam=500)
    s.nar("So the little red hen carried the wheat all the way to the mill. Her chicks followed her, peep, peep, peep!", ("face", "hen", 1, {"at": 0.0}), ("walk", "hen", 800, 676, {"at": 0.3, "speed": 62}),
          *[("walk", "ck%d" % (i + 1), 690 - 90 * i, 694, {"at": 0.5 + 0.2 * i, "speed": 68}) for i in range(3)], *[("sfx", "peep", {"at": 2.6 + 0.9 * i, "gain": 0.35}) for i in range(3)], tail=0.4)
    s.nar("The big mill turned and turned. The wheat became soft, white flour.", ("hold", "hen", None, {"at": 0.2}), ("pose", "hen", "happy", {"at": 0.4}), ("set", "mill", "turn", 7.0, {"at": 0.3, "dur": 7.0}),
          ("set", "mill", "flour", 1.0, {"at": 1.8, "dur": 1.5}), ("sfx", "creak", {"at": 0.4, "gain": 0.4}), ("sfx", "whoosh", {"at": 1.8, "gain": 0.4}), ("fx", "sparkle", 1030, 520, {"at": 2.2, "dur": 3.0, "r": 150}), tail=0.4)
    s.nar("Now she had three sacks of flour. One, two, three!", *[("set", "mill", "sacks", float(i + 1), {"at": -2.0 + 0.55 * i, "dur": 0.2}) for i in range(3)],
          *[("fx", "mark", 1126 + 50 * i, 520, {"at": -2.0 + 0.55 * i, "dur": 2.0, "text": str(i + 1), "color": RH_MARK[i]}) for i in range(3)], ("hop", "hen", {"at": -0.9}), tail=0.4)

    # ---------------------------------------------------------------- 6 who will help me make the dough?
    s = t.scene("Make the dough", "room", mood="happy", title="Make the dough")
    s.prop("counter", "counter", 820, 690, 1.0)
    _rh_cast(s, -200, (-420, -540, -660), (1500, 1620, 1740), fr_k=0.88, y=676)
    s.nar("Now the little red hen had flour. She went into her kitchen.", ("walk", "hen", 560, 676, {"fit": True}), *[("walk", "ck%d" % (i + 1), 440 - 95 * i, 694, {"at": 0.1 * i, "fit": True}) for i in range(3)],
          *[("walk", aid, x, 690, {"at": 0.4 + 0.25 * i, "fit": True}) for i, (aid, x) in enumerate(zip(RH_IDS, (1050, 1122, 1192)))], ("pose", "hen", "happy", {"at": -0.5}))
    _rh_ask(s, "Who will help me make the dough?", "Then I will make it myself!")
    s.nar("She mixed the flour with water. She pressed and pushed the dough. Squish, squish, squish!", ("hold", "hen", "dough", {"at": 0.0}), ("pose", "hen", "stitch", {"at": 0.4}),
          *[("fx", "dust", 600 + 20 * i, 600, {"at": 2.6 + 0.7 * i, "dur": 1.0, "size": 0.9}) for i in range(3)], *[("sfx", "pop", {"at": 2.6 + 0.7 * i, "gain": 0.5}) for i in range(3)], tail=0.4)
    s.nar("Her three little chicks helped, too. They sprinkled the flour, and they got flour on their feathers!", *[("hop", "ck%d" % (i + 1), {"at": 0.8 + 0.5 * i}) for i in range(3)],
          *[("fx", "dust", "ck%d" % (i + 1), 40, {"at": 0.9 + 0.5 * i, "dur": 1.0, "size": 0.7}) for i in range(3)], ("pose", "hen", "laugh", {"at": 3.0}), tail=0.4)

    # ---------------------------------------------------------------- 7 who will help me bake the bread?
    s = t.scene("Bake the bread", "room", mood="happy", title="Bake the bread")
    s.prop("oven", "oven", 400, 690, 1.0, door=0.0)
    _rh_cast(s, 690, (800, 890, 980), (1062, 1130, 1198), face=-1, fr_face=-1, hold="dough", fr_k=0.88, y=676)
    s.nar("Now the dough was ready for the oven.", *_rh_poses(RH_IDS, "sit"), ("pose", "hen", "happy", {"at": 0.4}))
    _rh_ask(s, "Who will help me bake the bread?", "Then I will bake it myself!", face=1, cam=900)
    s.nar("So the little red hen put the dough into the hot oven.", ("face", "hen", -1, {"at": 0.0}), ("walk", "hen", 580, 676, {"at": 0.3, "speed": 150}), ("set", "oven", "door", 1.0, {"at": 1.6, "dur": 0.8}),
          ("hold", "hen", None, {"at": 3.0}), ("pose", "hen", "happy", {"at": 3.0}), ("set", "oven", "door", 0.0, {"at": 3.6, "dur": 0.7}), ("sfx", "pop", {"at": 3.0}), tail=0.3)
    s.nar("She waited, and waited, and waited. The chicks waited, too. Tick, tock, tick, tock.", ("pose", "hen", "sit", {"at": 0.3}), *_rh_poses(("ck1", "ck2", "ck3"), "sit", at=0.5),
          *_rh_poses(RH_IDS, "nap"), ("fx", "steam", 400, 440, {"at": 0.6, "dur": 5.0}), ("cam", 520, 420, 1.12, {"at": 0.4, "dur": 3.0}),
          *[("sfx", "knock", {"at": 1.0 + 1.0 * i, "gain": 0.25}) for i in range(3)], tail=0.3)
    s.nar("Ding! The bread was ready!", ("cam", 640, 360, 1.0, {"at": 0.0, "dur": 0.8}), ("sfx", "ding", {"at": 0.4}), ("pose", "hen", "cheer", {"at": 0.6}), *_rh_poses(("ck1", "ck2", "ck3"), "cheer", at=0.6),
          ("set", "oven", "door", 1.0, {"at": 1.0, "dur": 0.7}), ("hold", "hen", "loaf", {"at": 1.6}), ("fx", "steam", 400, 440, {"at": 1.2, "dur": 3.0}), ("fx", "sparkle", 420, 520, {"at": 1.5, "dur": 2.4, "r": 140}), tail=0.3)
    s.nar("Mmm! What a yummy smell!", ("set", "oven", "door", 0.0, {"at": 0.4, "dur": 0.7}), ("face", "hen", 1, {"at": 0.4}), *_rh_poses(RH_IDS, "happy", at=0.3),
          *[("fx", "hearts", aid, 0, {"at": 0.6 + 0.2 * i, "dur": 2.4}) for i, aid in enumerate(RH_IDS)],
          *[("walk", aid, x, 690, {"at": 0.9 + 0.2 * i, "speed": 120}) for i, (aid, x) in enumerate(zip(RH_IDS, (905, 985, 1065)))], tail=0.3)

    # ---------------------------------------------------------------- 8 who will help me eat it?
    s = t.scene("Who will help me eat it?", "room", mood="sneaky", title="Who will help me eat it?")
    s.prop("tb", "picnic", 770, 700, 1.0, bread=0.0, plates=1.0)
    s.actor("hen", "hen", 770, 650, 1.15, face=1, **dict(RH_HEN, hold="loaf"))
    s.actor("ck1", "chick", 590, 654, 1.25, face=1, fur=RH_CHICK[0])
    s.actor("ck2", "chick", 940, 654, 1.25, face=-1, fur=RH_CHICK[1])
    s.actor("ck3", "chick", 1020, 654, 1.25, face=-1, fur=RH_CHICK[2])
    for (aid, kind, st), x in zip(RH_FR, (110, 215, 320)):
        s.actor(aid, kind, x, 700, 0.98, face=1, **st)
    s.nar("The bread was warm and golden. The little red hen put it on the table.", *_rh_poses(("ck1", "ck2", "ck3"), "happy@70"), ("pose", "hen", "happy", {"at": 0.3}), ("hold", "hen", None, {"at": 2.2}), ("set", "tb", "bread", 1.0, {"at": 2.2, "dur": 0.5}),
          ("fx", "sparkle", 770, 520, {"at": 2.3, "dur": 2.4, "r": 160}), ("sfx", "pop", {"at": 2.2}), tail=0.3)
    s.say("hen", "Now, who will help me eat the bread?", ("pose", "hen", "talk"), ("fx", "mark", "hen", 0, {"at": "30%", "dur": 2.2, "text": "?"}))
    for aid in RH_IDS:
        s.say(aid, "I will!", ("pose", aid, "cheer"), ("hop", aid, {"at": "40%"}), tail=0.25)
    ex = ("You did not help me plant the wheat.", "You did not help me cut the wheat.", "You did not help me take it to the mill.", "You did not help me make the dough.", "And you did not help me bake the bread.")
    s.say("hen", "No, no, no!", ("pose", "hen", "angry"), ("fx", "burst", 770, 340, {"at": 0.0, "dur": 1.4, "text": "NO!", "color": "#E2362F"}), ("pose", "pig", "sad"), ("pose", "goat", "sad"), ("pose", "hare", "sad"), tail=0.3)
    for i, line in enumerate(ex):
        s.say("hen", line, ("pose", "hen", "talk"), ("fx", "mark", "hen", 0, {"at": "30%", "dur": 2.0, "text": str(i + 1), "color": RH_MARK[i]}), tail=0.2)
    s.say("hen", "So my chicks and I will eat it ourselves!", ("pose", "hen", "proud"), ("hop", "hen", {"at": "60%"}), tail=0.3)
    s.nar("Munch, munch, munch! It was so, so yummy. And the pig, the goat, and the hare watched with hungry tummies. Grumble, grumble!", ("pose", "hen", "eat", {"at": 0.3}),
          *_rh_poses(("ck1", "ck2", "ck3"), "eat@70", at=0.3), *[("sfx", "munch", {"at": 0.5 + 0.7 * i, "gain": 0.6}) for i in range(3)], ("sfx", "rumble", {"at": 4.0, "gain": 0.7}),
          ("sfx", "rumble", {"at": 5.4, "gain": 0.7}), tail=0.5)

    # ---------------------------------------------------------------- 9 sorry, little red hen
    s = t.scene("We are sorry", "room", mood="calm", title="We are sorry")
    s.prop("tb", "picnic", 770, 700, 1.0, bread=1.0, plates=1.0)
    s.actor("hen", "hen", 770, 650, 1.15, face=1, **RH_HEN)
    s.actor("ck1", "chick", 590, 654, 1.25, face=1, fur=RH_CHICK[0])
    s.actor("ck2", "chick", 940, 654, 1.25, face=-1, fur=RH_CHICK[1])
    s.actor("ck3", "chick", 1020, 654, 1.25, face=-1, fur=RH_CHICK[2])
    for (aid, kind, st), x in zip(RH_FR, (110, 215, 320)):
        s.actor(aid, kind, x, 700, 0.98, face=1, **st)
    s.say("pig", "Oh dear. We should have helped you.", *_rh_poses(("ck1", "ck2", "ck3"), "idle@70"), ("pose", "pig", "sad"), *_rh_poses(("goat", "hare"), "sad"), ("pose", "hen", "idle"))
    s.say("goat", "We are sorry, little red hen.", ("pose", "goat", "sad"), ("pose", "pig", "sad"))
    s.say("hare", "Next time, we will help you. We promise!", ("pose", "hare", "happy"), ("hop", "hare", {"at": "50%"}), ("pose", "pig", "happy"), ("pose", "goat", "happy"))
    s.nar("The little red hen smiled a big smile.", ("pose", "hen", "happy", {"at": 0.3}), ("fx", "hearts", "hen", 0, {"at": 0.5, "dur": 3.0}), tail=0.3)
    s.say("hen", "Thank you, my friends. Next time, we will do it together!", ("pose", "hen", "cheer"), ("hop", "hen", {"at": "50%"}), ("fx", "sparkle", 770, 420, {"at": "20%", "dur": 3.0, "r": 300}))

    # ---------------------------------------------------------------- 10 everybody helps: five steps from one to five
    s = t.scene("Everybody helps", "meadow_open", mood="triumph", title="Everybody helps")
    s.prop("p1", "wheat", 130, 500, 0.5, grow=0.2, show=False)
    s.prop("p2", "wheat", 385, 500, 0.5, grow=1.0, cut=1.0, show=False)
    s.prop("p3", "mill", 650, 500, 0.5, spin=0.0, show=False)
    s.prop("p4", "counter", 905, 500, 0.5, show=False)
    s.prop("p5", "oven", 1160, 500, 0.55, door=0.0, show=False)
    s.actor("hen", "hen", 610, 700, 0.9, face=1, **RH_HEN)
    for i, x in enumerate((510, 430, 350)):
        s.actor("ck%d" % (i + 1), "chick", x, 712, 0.95, face=1, fur=RH_CHICK[i])
    for (aid, kind, st), x in zip(RH_FR, (720, 820, 920)):
        s.actor(aid, kind, x, 700, 0.82, face=-1, **st)
    xs5 = (130, 385, 650, 905, 1160)
    everyone = ("hen", "ck1", "ck2", "ck3") + RH_IDS
    s.nar("The next day, they all worked together. Everybody helped!", *_rh_poses(everyone, "cheer", at=0.4), ("fx", "confetti", 0, 0, {"at": 0.5, "dur": 3.0}), tail=0.3)
    steps = (("They planted the wheat. One!", "p1", "plant"), ("They cut the wheat. Two!", "p2", "stitch"), ("They took it to the mill. Three!", "p3", "happy"),
             ("They made the dough. Four!", "p4", "stitch"), ("And they baked the bread. Five!", "p5", "cheer"))
    for i, (line, pid, pose) in enumerate(steps):
        extra = [("set", "p3", "turn", 4.0, {"at": 0.3, "dur": 5.0})] if i == 2 else ([("set", "p5", "door", 1.0, {"at": 0.6, "dur": 0.8})] if i == 4 else [])
        s.nar(line, ("show", pid, {"at": 0.0}), ("fx", "sparkle", xs5[i], 380, {"at": 0.1, "dur": 2.2, "r": 150}), ("fx", "mark", xs5[i], 250, {"at": -1.0, "dur": 2.4, "text": str(i + 1), "color": RH_MARK[i]}),
              *_rh_poses(everyone, pose, at=0.2), ("hop", ("hen", "pig", "goat", "hare")[i % 4], {"at": 0.6}), *extra, tail=0.3)

    # ---------------------------------------------------------------- 11 a big feast for everybody
    s = t.scene("A big feast", "room", mood="triumph", title="A big feast")
    s.prop("tb", "picnic", 640, 704, 1.0, bread=0.0, plates=1.0)
    s.actor("hen", "hen", 640, 654, 1.15, face=1, **RH_HEN)
    for i, x in enumerate((480, 800, 880)):
        s.actor("ck%d" % (i + 1), "chick", x, 656, 1.25, face=1 if i == 0 else -1, fur=RH_CHICK[i])
    for (aid, kind, st), x in zip(RH_FR, (135, 240, 1140)):
        s.actor(aid, kind, x, 700, 0.98, face=1 if x < 640 else -1, **st)
    s.nar("At last, the bread was ready. This time, there were three big, golden loaves. One, two, three!", ("pose", "hen", "happy", {"at": 0.3}), *_rh_poses(("ck1", "ck2", "ck3"), "happy@70"),
          *[("set", "tb", "bread", float(i + 1), {"at": -2.0 + 0.55 * i, "dur": 0.4}) for i in range(3)], *[("fx", "mark", 640 + 110 * (i - 1), 380, {"at": -2.0 + 0.55 * i, "dur": 2.0, "text": str(i + 1), "color": RH_MARK[i]}) for i in range(3)],
          ("fx", "confetti", 0, 0, {"at": -1.0, "dur": 90.0}), tail=0.3)
    s.say("hen", "Who will help me eat the bread?", ("pose", "hen", "talk"), ("fx", "mark", "hen", 0, {"at": "30%", "dur": 2.2, "text": "?"}))
    for aid in RH_IDS:
        s.say(aid, "I will!", ("pose", aid, "cheer"), ("hop", aid, {"at": "40%"}), tail=0.25)
    s.say("hen", "Yes! Come and eat, my dear friends.", ("pose", "hen", "cheer"), ("hop", "hen", {"at": "55%"}), ("fx", "hearts", "hen", 0, {"at": "40%", "dur": 3.0}))
    s.nar("They all sat down together. Munch, munch, munch! It was the yummiest bread in the whole wide world.", ("pose", "hen", "eat", {"at": 0.4}), *_rh_poses(("ck1", "ck2", "ck3"), "eat@70", at=0.4), *_rh_poses(RH_IDS, "eat", at=0.4),
          *[("sfx", "munch", {"at": 0.6 + 0.7 * i, "gain": 0.6}) for i in range(3)], ("fx", "notes", "hen", -40, {"at": 1.0, "dur": 5.0}), tail=0.4)
    s.nar("And they all lived happily together on the farm.", ("pose", "hen", "happy", {"at": 0.3}), *_rh_poses(RH_IDS, "happy", at=0.3), *_rh_poses(("ck1", "ck2", "ck3"), "happy@70", at=0.3),
          ("fx", "hearts", "hen", 0, {"at": 0.6, "dur": 3.0}), tail=0.8)

    _outro(t, "Remember, little ones: when we all help each other, the work is easier, and the bread tastes even better!", caption="Let's help each other!")
    return t


# ================================================================================================ the lion and the mouse
LM_Y, LM_MY = 648, 690                                                              # the lion's feet and the (nearer) mouse's feet on the forest floor
LM_FR = (("fox", "fox", 1500), ("hare", "hare", 1620), ("bear", "bear", 1760))       # three forest friends who greet the king
LM_FRY = {"fox": 662, "hare": 668, "bear": 672}
LM_FRK = {"fox": 0.95, "hare": 0.95, "bear": 0.9}
# timings that must follow single words of the narration (measured with the real voices; the languages differ in length): z = seconds the lion snores (zzz) while the mouse arrives / runs
# over him (scene 4); roar / sq / hop = the roar, the squeak and the mouse hop in "big, loud roar ... tiny, quiet squeak" (scene 2); pops = the three tickle pops, spark = the sparkle on the
# lion's nose (seconds from the END of the beat, scene 4); gnaw = start and length of the gnawing on the three "nibbles" (from the end of the beat, scene 10)
LMT = {"en": dict(z=(6.7, 6.6), roar=2.0, sq=4.9, hop=4.6, pops=(-2.2, -1.5, -0.85), spark=(-2.4, 2.4), gnaw=(-2.1, 1.9)),
       "tr": dict(z=(6.6, 5.65), roar=2.45, sq=5.7, hop=5.45, pops=(-1.75, -1.3, -0.9), spark=(-1.9, 1.9), gnaw=(-2.55, 2.3))}


def _lm_friends(s, xs, face=-1):
    for (aid, kind, _), x in zip(LM_FR, xs):
        s.actor(aid, kind, x, LM_FRY[aid], LM_FRK[aid], face=face)


def lion_and_mouse(lang="en"):
    lmt = LMT.get(lang, LMT["en"])
    lz = lmt["z"]
    t = Tale("tale-lion-and-mouse", "The Lion and the Mouse | Fairy Tale Story for Kids | Bibi Buzz TV",
             "Can a tiny mouse help a big, strong lion? Watch this classic fable from old Greece: a lion catches a little mouse, but he lets her go. Later, the lion is stuck in a hunter's net, "
             "and the mouse runs to help him. Learn the opposites big and small and loud and quiet, count three ropes from one to three, and find out why kindness always comes back. "
             "A gentle, colorful animated story in simple English for toddlers and preschoolers.",
             TAGS + ["the lion and the mouse", "lion and mouse story", "aesop fables", "fables for kids", "kindness story", "big and small", "opposites for kids",
                     "counting to three", "moral stories for kids", "be kind to everyone"],
             {"nar": NAR, "lion": ("en-US-ChristopherNeural", "-12%", "-26Hz"), "mouse": (ANA, "+4%", "+26Hz"), "fox": ("en-US-EricNeural", "-2%", "+8Hz"),
              "hare": ("en-US-EricNeural", "+8%", "+14Hz"), "bear": (GUY, "-8%", "-16Hz")}, lang=lang)
    t.bubble_tint = {"lion": "#FFE9C2", "mouse": "#ECEAF6", "fox": "#FFE6D6", "hare": "#FFF0DC", "bear": "#EADBC8"}
    t.cover = dict(bg="forest", title=("THE LION AND", "THE MOUSE"), size=100, gap=100, props=[],
                   actors=[("lion", "lion", 470, 722, 1.5, 1, "proud", {}), ("mouse", "mouse", 900, 730, 1.15, -1, "cheer", {})])
    _intro(t, ("THE LION AND", "THE MOUSE"), "Today's story is... The Lion and the Mouse!")

    # ---------------------------------------------------------------- 1 a big lion, the king of the forest
    s = t.scene("A big lion", "forest", mood="happy", title="A big lion")
    s.actor("lion", "lion", -240, LM_Y, 1.2, face=1)
    _lm_friends(s, [x for (_, _, x) in LM_FR])
    s.nar("Once upon a time, a big lion lived in a forest.", ("walk", "lion", 520, LM_Y, {"fit": True}), ("pose", "lion", "proud", {"at": -0.7}))
    s.nar("He had big paws, a big golden mane, and a big, loud roar!", ("pose", "lion", "proud"), ("hop", "lion", {"at": "55%"}), ("fx", "sparkle", 520, 400, {"at": "20%", "dur": 3.0, "r": 250}))
    s.say("lion", "Roar!", ("cam", 520, 420, 1.2, {"at": 0.0, "dur": 0.6}), ("fx", "burst", 520, 240, {"at": 0.0, "dur": 1.7, "text": "ROAR!", "color": "#E2362F"}),
          ("sfx", "roar", {"at": 0.0}), ("pose", "lion", "proud"), tail=0.6)
    s.nar("All the animals knew him. They called him the king of the forest.", ("cam", 640, 360, 1.0, {"at": 0.0, "dur": 0.9}), ("pose", "lion", "happy", {"at": 0.6}),
          *[("walk", aid, x, y, {"at": 0.2 + 0.3 * i, "speed": 190}) for i, (aid, x, y) in enumerate((("fox", 880, 662), ("hare", 1000, 668), ("bear", 1130, 672)))])
    s.say("fox", "Good morning, King Lion!", ("pose", "fox", "wave"), ("face", "lion", 1))
    s.say("bear", "What a lovely day, King Lion!", ("pose", "bear", "wave"), ("pose", "fox", "happy"))
    s.say("lion", "Good morning, my friends!", ("pose", "lion", "cheer"), ("hop", "lion", {"at": "50%"}), ("fx", "hearts", "lion", 0, {"at": "40%", "dur": 2.6}), tail=0.5)

    # ---------------------------------------------------------------- 2 big and small, loud and quiet
    s = t.scene("Big and small", "forest", mood="happy", title="Big and small")
    s.actor("lion", "lion", 420, LM_Y, 1.2, face=1)
    s.actor("mouse", "mouse", 1500, LM_MY, 0.6, face=-1)
    s.nar("A tiny mouse lived in the forest, too.", ("walk", "mouse", 880, LM_MY, {"fit": True, "pose": "run"}), ("pose", "mouse", "happy", {"at": -0.6}), ("sfx", "squeak", {"at": "75%"}))
    s.nar("The lion was big.", ("pose", "lion", "proud"), ("fx", "burst", 420, 170, {"at": "62%", "dur": 1.7, "text": "BIG!", "color": "#E8832A"}))
    s.nar("And the mouse was small.", ("hop", "mouse", {"at": "40%"}), ("fx", "burst", 880, 470, {"at": "58%", "dur": 1.7, "text": "small", "color": "#5B8EE6", "size": 0.55}))
    s.nar("The lion had a big, loud roar. The mouse had a tiny, quiet squeak.", ("pose", "lion", "proud"), ("sfx", "roar", {"at": lmt["roar"], "gain": 0.5}),
          ("sfx", "squeak", {"at": lmt["sq"]}), ("hop", "mouse", {"at": lmt["hop"]}))
    s.nar("The little mouse loved to run and play all day long.", ("walk", "mouse", 700, LM_MY, {"at": 0.2, "speed": 320, "pose": "run"}), ("walk", "mouse", 1120, LM_MY, {"speed": 320, "pose": "run"}),
          ("walk", "mouse", 860, LM_MY, {"speed": 320, "pose": "run"}), ("hop", "mouse", {"at": -0.8}), tail=0.5)

    # ---------------------------------------------------------------- 3 nap time under a big tree
    s = t.scene("Nap time", "forest", mood="calm", title="Nap time")
    s.prop("tree", "bigtree", 930, 610, 1.0)
    s.actor("lion", "lion", -240, LM_Y, 1.2, face=1)
    s.nar("One hot, sunny day, the big lion felt very sleepy.", ("walk", "lion", 700, LM_Y, {"fit": True, "pose": "walk"}), ("pose", "lion", "tired", {"at": -1.3}), ("sfx", "yawn", {"at": -1.6}))
    s.nar("He lay down under a big tree, and he fell fast asleep. Zzz, zzz, zzz.", ("pose", "lion", "nap"), ("fx", "zzz", "lion", 0, {"at": 0.8, "dur": 12.0}),
          ("cam", 720, 440, 1.12, {"at": 0.4, "dur": 3.0}), tail=0.4)
    s.wait(2.6, ("sfx", "snore", {"at": 0.1}))

    # ---------------------------------------------------------------- 4 tickle, tickle: the mouse runs over the sleeping lion
    s = t.scene("Tickle, tickle!", "forest", mood="sneaky", title="Tickle, tickle!")
    s.prop("tree", "bigtree", 930, 610, 1.0)
    s.actor("lion", "lion", 700, LM_Y, 1.2, face=1)
    s.actor("mouse", "mouse", -140, LM_MY, 0.6, face=1, flat=True, zy=900)
    s.wait(0.1, ("pose", "lion", "nap"), ("cam", 720, 440, 1.12, {"at": 0.0, "dur": 0.05}))
    s.nar("Just then, the little mouse came running by. She was playing, and she did not see the lion.", ("walk", "mouse", 520, LM_MY, {"fit": True, "pose": "run"}), ("sfx", "snore", {"at": 0.5, "gain": 0.5}), ("fx", "zzz", "lion", 0, {"at": 0.0, "dur": lz[0]}))
    s.nar("She ran up his paw, over his tummy, and across his nose. Tickle, tickle, tickle!", ("walk", "mouse", 590, 686, {"at": 0.3, "speed": 110, "pose": "run"}),
          ("walk", "mouse", 650, 604, {"speed": 110, "pose": "run"}), ("walk", "mouse", 690, 528, {"speed": 110, "pose": "run"}), ("walk", "mouse", 722, 476, {"speed": 90, "pose": "run"}),
          ("pose", "mouse", "happy", {"at": 3.5}), ("walk", "mouse", 790, 566, {"at": -0.95, "speed": 200, "pose": "run"}), ("walk", "mouse", 860, 686, {"speed": 240, "pose": "run"}),
          ("fx", "sparkle", 722, 470, {"at": lmt["spark"][0], "dur": lmt["spark"][1], "r": 120}), *[("sfx", "pop", {"at": a, "gain": 0.4}) for a in lmt["pops"]],
          ("pose", "lion", "surprised", {"at": -0.5}), ("fx", "zzz", "lion", 0, {"at": 0.0, "dur": lz[1]}))
    s.say("lion", "Roar! Who woke me up?", ("cam", 700, 430, 1.2, {"at": 0.0, "dur": 0.5}), ("pose", "lion", "angry"), ("fx", "burst", 700, 240, {"at": 0.0, "dur": 1.7, "text": "ROAR!", "color": "#E2362F"}),
          ("sfx", "roar", {"at": 0.0}), ("pose", "mouse", "scared"), ("sfx", "squeak", {"at": 0.4}), tail=0.5)

    # ---------------------------------------------------------------- 5 caught
    s = t.scene("Caught!", "forest", mood="tense", title="Caught!")
    s.actor("lion", "lion", 500, LM_Y, 1.2, face=1)
    s.actor("mouse", "mouse", 770, LM_MY, 0.6, face=-1)
    s.nar("The lion caught the little mouse with his big paw.", ("pose", "lion", "angry"), ("pose", "mouse", "scared"), ("fx", "sweat", "mouse", 0, {"at": 0.6, "dur": 5.0}), ("cam", 640, 420, 1.15, {"at": 0.0, "dur": 1.0}))
    s.say("lion", "Nobody wakes up the king of the forest!", ("pose", "lion", "angry"), ("fx", "burst", 500, 170, {"at": "20%", "dur": 1.7, "text": "GRR!", "color": "#E2362F", "size": 0.8}), ("sfx", "rumble", {"at": 0.0, "gain": 0.6}))
    s.say("mouse", "Please, Mr. Lion! Please let me go!", ("pose", "mouse", "scared"), ("hop", "mouse", {"at": "60%"}), ("sfx", "squeak", {"at": 0.1}))
    s.say("mouse", "I am sorry I woke you up. If you let me go, I will help you one day. I promise!", ("pose", "mouse", "sad"), ("pose", "lion", "think", {"at": "70%"}), tail=0.5)

    # ---------------------------------------------------------------- 6 a kind heart
    s = t.scene("A kind heart", "forest", mood="calm", title="A kind heart")
    s.actor("lion", "lion", 500, LM_Y, 1.2, face=1)
    s.actor("mouse", "mouse", 770, LM_MY, 0.6, face=-1)
    s.wait(0.1, ("pose", "lion", "think"), ("pose", "mouse", "sad"), ("cam", 640, 420, 1.15, {"at": 0.0, "dur": 0.05}))
    s.say("lion", "Ha, ha, ha! You are so tiny! How can a little mouse help a big lion?", ("pose", "lion", "laugh"), ("hop", "lion", {"at": "45%"}), ("pose", "mouse", "shrug", {"at": "70%"}))
    s.nar("But the lion had a kind heart. So he smiled, and he lifted his paw.", ("pose", "lion", "happy", {"at": 0.5}), ("fx", "hearts", "lion", 0, {"at": 1.4, "dur": 3.0}),
          ("pose", "mouse", "surprised", {"at": 3.9}), ("fx", "mark", "mouse", -10, {"at": 4.0, "dur": 2.0, "text": "!"}))
    s.say("lion", "All right, little mouse. You may go.", ("pose", "lion", "happy"), ("face", "lion", 1))
    s.say("mouse", "Thank you, thank you, Mr. Lion!", ("pose", "mouse", "cheer"), ("hop", "mouse", {"at": "40%"}), ("walk", "mouse", 1500, LM_MY, {"at": "75%", "speed": 380, "pose": "run"}),
          ("cam", 640, 360, 1.0, {"at": "50%", "dur": 1.0}), ("sfx", "squeak", {"at": "75%"}), tail=0.6)

    # ---------------------------------------------------------------- 7 a trap in the trees
    s = t.scene("A trap!", "forest", mood="tense", title="A trap!")
    s.prop("net", "net", 640, LM_Y + 14, 1.0, drop=0.0)
    s.actor("lion", "lion", -250, LM_Y, 1.2, face=1)
    s.nar("A few days later, some hunters hung a big net in the trees. It was a trap!", ("cam", 640, 270, 1.3, {"at": 0.6, "dur": 1.6}), ("sfx", "creak", {"at": 0.8, "gain": 0.4}))
    s.nar("The lion did not see the net. He walked, and walked, and walked.", ("cam", 640, 360, 1.0, {"at": 0.0, "dur": 1.0}), ("walk", "lion", 640, LM_Y, {"fit": True, "pose": "walk"}))
    s.nar("Whoosh! The net fell down on the lion!", ("pose", "lion", "surprised", {"at": 0.9}), ("set", "net", "drop", 1.0, {"at": 0.9, "dur": 0.9}), ("sfx", "whoosh", {"at": 0.9, "gain": 0.7}),
          ("sfx", "thud", {"at": 1.8, "gain": 0.9}), ("fx", "dust", 540, LM_Y + 36, {"at": 1.8, "dur": 1.2, "size": 0.9}), ("fx", "dust", 740, LM_Y + 36, {"at": 1.85, "dur": 1.2, "size": 0.9}),
          ("pose", "lion", "scared", {"at": 2.0}), tail=0.5)

    # ---------------------------------------------------------------- 8 stuck
    s = t.scene("Stuck!", "forest", mood="tense", title="Stuck!")
    s.prop("net", "net", 640, LM_Y + 14, 1.0, drop=1.0)
    s.actor("lion", "lion", 640, LM_Y, 1.2, face=1)
    s.wait(0.1, ("pose", "lion", "scared"), ("cam", 640, 400, 1.1, {"at": 0.0, "dur": 0.05}))
    s.say("lion", "Roar! Help! Somebody, help me!", ("pose", "lion", "scared"), ("sfx", "roar", {"at": 0.0}), ("fx", "burst", 640, 130, {"at": 0.0, "dur": 1.7, "text": "HELP!", "color": "#E2362F"}))
    s.nar("The big lion pulled and pulled. But the net was too strong.", ("pose", "lion", "strain"), ("fx", "sweat", "lion", 0, {"at": 0.6, "dur": 5.0}), ("sfx", "creak", {"at": 0.8, "gain": 0.5}),
          ("sfx", "creak", {"at": 2.2, "gain": 0.5}))
    s.nar("He could not get out. The lion felt very sad.", ("pose", "lion", "sad", {"at": 1.4}), tail=0.6)

    # ---------------------------------------------------------------- 8b the forest friends come and try to help (but the net is too strong)
    s = t.scene("Friends try to help", "forest", mood="tense", title="Friends try to help")
    s.prop("net", "net", 640, LM_Y + 14, 1.0, drop=1.0)
    s.actor("lion", "lion", 640, LM_Y, 1.2, face=1)
    _lm_friends(s, [x for (_, _, x) in LM_FR])
    s.wait(0.1, ("pose", "lion", "sad"), ("cam", 640, 400, 1.0, {"at": 0.0, "dur": 0.05}))
    s.nar("The fox, the hare, and the bear heard the roar. They ran to help the lion.", ("walk", "fox", 960, LM_FRY["fox"], {"fit": True, "pose": "run"}),
          ("walk", "hare", 1060, LM_FRY["hare"], {"fit": True, "pose": "run"}), ("walk", "bear", 1170, LM_FRY["bear"], {"fit": True, "pose": "run"}), tail=0.3)
    s.say("fox", "Do not worry, King Lion! We will pull the net!", ("pose", "fox", "wave"), ("hop", "fox", {"at": "60%"}))
    s.say("bear", "One, two, three, pull!", *[("pose", a, "pull", {"at": "74%"}) for a in ("fox", "hare", "bear")], ("sfx", "creak", {"at": "82%", "gain": 0.4}), tail=0.3)
    s.nar("They tugged and tugged. But the strong net did not move.", *[("pose", a, "strain") for a in ("fox", "hare", "bear")], ("sfx", "creak", {"at": 0.6, "gain": 0.5}),
          ("sfx", "creak", {"at": 2.0, "gain": 0.5}), ("fx", "sweat", "bear", 0, {"at": 0.5, "dur": 3.5}))
    s.say("hare", "It is too strong for us!", ("pose", "hare", "sad"), ("pose", "fox", "sad"), ("pose", "bear", "sad"))
    s.say("lion", "Oh no. Nobody can help me now.", ("pose", "lion", "sad"), tail=0.6)

    # ---------------------------------------------------------------- 9 the mouse hears the roar and runs
    s = t.scene("A friend needs help", "forest", world=2600, mood="chase", title="A friend needs help", drift=0.0)
    s.actor("mouse", "mouse", 250, LM_MY, 0.6, face=1)
    s.wait(0.1, ("follow", "mouse", 300, 1.0, {"dur": 3600}))
    s.nar("Far, far away, the little mouse heard a loud roar.", ("pose", "mouse", "surprised", {"at": -1.4}), ("sfx", "roar", {"at": -1.15, "gain": 0.3}), ("fx", "mark", "mouse", -10, {"at": -1.3, "dur": 2.2, "text": "!"}))
    s.say("mouse", "That is the lion! My friend is in trouble!", ("pose", "mouse", "scared"), ("hop", "mouse", {"at": "60%"}))
    s.nar("She ran, and ran, and ran, as fast as her little legs could go.", ("walk", "mouse", 2350, LM_MY, {"fit": True, "pose": "run"}), ("fx", "speed", "mouse", 0, {"dur": 9.0, "dir": 1}),
          ("fx", "dust", 700, LM_MY + 8, {"at": 1.2, "dur": 1.0, "size": 0.8}), tail=0.3)

    # ---------------------------------------------------------------- 10 nibble, nibble, nibble: one, two, three ropes
    s = t.scene("Nibble, nibble, nibble!", "forest", mood="triumph", title="Nibble, nibble, nibble!")
    s.prop("net", "net", 700, LM_Y + 14, 1.0, drop=1.0)
    s.actor("lion", "lion", 700, LM_Y, 1.2, face=-1)
    s.actor("mouse", "mouse", -140, LM_MY, 0.6, face=1)
    s.wait(0.1, ("pose", "lion", "sad"))
    s.say("mouse", "Do not worry, Mr. Lion! I am here!", ("walk", "mouse", 372, LM_MY, {"fit": True, "pose": "run"}), ("pose", "mouse", "cheer", {"at": -0.5}))
    s.say("lion", "Little mouse! You came to help me!", ("pose", "lion", "surprised"), ("pose", "lion", "happy", {"at": "60%"}), ("fx", "hearts", "lion", 0, {"at": "50%", "dur": 2.4}))
    s.nar("The little mouse had tiny, sharp teeth. She began to chew the rope. Nibble, nibble, nibble!", ("cam", 520, 470, 1.4, {"at": 0.4, "dur": 1.4}), ("pose", "mouse", "eat", {"at": 3.6}),
          ("sfx", "gnaw", {"at": lmt["gnaw"][0]}), ("set", "net", "cut", 0.7, {"at": lmt["gnaw"][0], "dur": lmt["gnaw"][1]}), ("pose", "lion", "sad", {"at": 3.0}))
    for i, line in enumerate(("Snap! The first rope was broken. One!", "Nibble, nibble, nibble! Snap! The second rope was broken. Two!", "Nibble, nibble, nibble! Snap! The third rope was broken. Three!")):
        gn = [("sfx", "gnaw", {"at": 0.2, "gain": 0.5})] if i else []
        s.nar(line, ("pose", "mouse", "eat"), *gn, ("sfx", "snap", {"at": 0.4 if i == 0 else 2.1}), ("set", "net", "cut", float(i + 1), {"at": 0.4 if i == 0 else 2.1, "dur": 0.25}),
              ("fx", "mark", "mouse", -12, {"at": -1.2, "dur": 2.2, "text": str(i + 1), "color": RH_MARK[i]}), ("hop", "mouse", {"at": -1.0}), ("fx", "sparkle", 420, 600, {"at": -1.2, "dur": 1.8, "r": 110}))
    s.nar("And the net fell open!", ("cam", 640, 360, 1.0, {"at": 0.0, "dur": 1.3}), ("set", "net", "open", 1.0, {"at": 0.3, "dur": 1.4}), ("sfx", "whoosh", {"at": 0.3, "gain": 0.6}),
          ("pose", "lion", "cheer", {"at": 0.6}), ("pose", "mouse", "cheer", {"at": 0.6}), ("fx", "sparkle", 700, 400, {"at": 0.5, "dur": 3.0, "r": 280}), ("sfx", "tada", {"at": 0.8, "gain": 0.3}), tail=0.5)

    # ---------------------------------------------------------------- 11 free at last, and best friends
    s = t.scene("Free at last!", "forest", mood="triumph", title="Free at last!")
    s.prop("net", "net", 640, LM_Y + 14, 1.0, drop=1.0, cut=3.0, open=1.0)
    s.actor("lion", "lion", 400, LM_Y, 1.2, face=1)
    s.actor("mouse", "mouse", 580, LM_MY, 0.6, face=-1, flat=True, zy=900)
    s.wait(0.1, ("pose", "lion", "cheer"), ("pose", "mouse", "cheer"))
    s.say("lion", "I am free! Thank you, little mouse!", ("pose", "lion", "cheer"), ("hop", "lion", {"at": "40%"}), ("fx", "confetti", 0, 0, {"at": 0.2, "dur": 4.0}))
    s.say("lion", "You are so small, but you have a very big heart.", ("pose", "lion", "happy"), ("fx", "hearts", "lion", 0, {"at": "50%", "dur": 3.0}), ("pose", "mouse", "happy"))
    s.say("mouse", "You were kind to me, Mr. Lion. So I wanted to help you.", ("pose", "mouse", "happy"), ("hop", "mouse", {"at": "60%"}), ("fx", "hearts", "mouse", 0, {"at": "60%", "dur": 2.6}))
    s.nar("From that day on, the lion and the mouse were the very best of friends.", ("walk", "mouse", 400, 362, {"at": 0.4, "dur": 0.8, "pose": "jump"}), ("pose", "mouse", "cheer", {"at": 1.4}),
          ("pose", "lion", "happy", {"at": 1.4}), ("fx", "sparkle", 400, 380, {"at": 1.4, "dur": 3.0, "r": 220}), ("sfx", "tada", {"at": 1.4, "gain": 0.3}), tail=0.6)

    # ---------------------------------------------------------------- 12 hooray for the little mouse
    s = t.scene("Hooray!", "meadow_open", mood="triumph", title="Hooray!")
    s.actor("lion", "lion", 470, LM_Y, 1.2, face=1)
    s.actor("mouse", "mouse", 470, 362, 0.6, face=1, flat=True, zy=900)
    _lm_friends(s, (860, 980, 1110))
    s.wait(0.1, ("pose", "mouse", "cheer"), ("pose", "lion", "proud"))
    s.nar("All the animals in the forest cheered for the brave little mouse.", *[("pose", a, "cheer", {"at": 0.4}) for a in ("fox", "hare", "bear")], ("pose", "lion", "cheer", {"at": 0.4}),
          ("fx", "confetti", 0, 0, {"at": 0.5, "dur": 90.0}), *[("hop", a, {"at": 0.8 + 0.3 * i}) for i, a in enumerate(("fox", "hare", "bear"))])
    s.say("fox", "Hip, hip, hooray!", ("pose", "fox", "cheer"), ("hop", "fox", {"at": "40%"}), tail=0.2)
    s.say("bear", "Hooray for the little mouse!", ("pose", "bear", "cheer"), ("hop", "bear", {"at": "40%"}), ("fx", "hearts", "mouse", 0, {"at": "50%", "dur": 3.0}), tail=0.6)

    _outro(t, "Remember, little ones: be kind to everyone, big or small. Even the smallest friend can help in a very big way!", caption="Be kind to everyone!")
    return t


# ================================================================================================ the boy who cried wolf
BW_Y = 690                                                                          # the people's feet on the grass
BW_BOY = dict(boy="#4C9AE6", hair="#8B5A2B", hat_kind="straw", hat_color="#E2574C", hold="crook")
BW_FARMER = dict(gramps="#7FB069", hair="#FFFFFF", hat_kind="straw", hat_color="#3E8EDE", hold="sheaf")
BW_GRANNY = dict(granny="#E86A92", hair="#E8E8EE", hold="broom")
BW_MUM = dict(dress="#FF9B5E", hair="#6B3A1E", hold="basket")
BW_WOLF = dict(fur="#7B879B", scarf=None)
BW_MARK = ("#E2574C", "#F2A93B", "#3DB54A", "#3E8EDE", "#9B5CD6")
BW_SX = (740, 850, 960, 1070, 1180)                                                  # the five sheep, in a row on the hill
BW_SY = (706, 698, 710, 700, 708)
BW_SK = 0.8
BW_DX = (300, 410, 520, 630, 740)                                                  # the sheep at dusk (the wolf comes from the right)
BW_BX = 980                                                                          # the boy at dusk
BW_FX = (700, 800, 900, 1000, 1100)                                                  # the sheep in the dark forest
BW_VX = (150, 275, 400)                                                              # the three villagers (farmer, granny, mum), left of the boy
# seconds after the start of the narration beat at which the five number words are SAID (measured on test renders with the real voice: the voice starts 0.25 s
# after the beat does); the numbers pop up over the sheep on these moments
BW_COUNT1 = {"en": (0.22, 0.75, 1.50, 2.11, 2.88), "tr": (0.35, 0.81, 1.27, 1.73, 2.19)}          # "One, two, three, four, five!"
BW_COUNT2 = {"en": (0.22, 0.72, 1.24, 2.19, 2.88), "tr": (0.30, 0.80, 1.30, 1.80, 2.30)}          # "One, two, three, four, five! All the sheep were safe."


def _bw_sheep(s, xs=BW_SX, face=-1, ys=BW_SY):
    for i, (x, y) in enumerate(zip(xs, ys)):
        s.actor("sh%d" % (i + 1), "sheep", x, y, BW_SK, face=face)


def _bw_folk(s, xs=BW_VX, face=1, y=BW_Y):
    s.actor("farmer", "girl", xs[0], y, 1.0, face=face, **BW_FARMER)
    s.actor("granny", "girl", xs[1], y, 1.0, face=face, **BW_GRANNY)
    s.actor("mum", "girl", xs[2], y, 1.0, face=face, **BW_MUM)


def _bw_poses(pose, ids=("farmer", "granny", "mum"), at=0.0, **o):
    return [("pose", a, pose, dict(at=at + 0.12 * i, **o)) for i, a in enumerate(ids)]


def _bw_village(s, cx=(230, 640, 1050)):
    for i, (x, wall, roof) in enumerate(zip(cx, ("#FFE9C9", "#FFF1D0", "#E9F3FF"), ("#D9654F", "#3E8EDE", "#8E6BD6"))):
        s.prop("home%d" % i, "cottage", x, 560, 0.46, wall=wall, roof=roof)


def boy_who_cried_wolf(lang="en"):
    t = Tale("tale-boy-who-cried-wolf", "The Boy Who Cried Wolf | Fairy Tale Story for Kids | Bibi Buzz TV",
             "Why should we always tell the truth? Watch this classic fable from old Greece: a bored little shepherd boy shouts \"Wolf! Wolf!\" just for fun, and the villagers run to help him, "
             "again and again. But when a real wolf comes, nobody believes him! Count five fluffy sheep from one to five, learn that a lie can make people sad, "
             "and find out why we should always tell the truth. A gentle, colorful animated story in simple English for toddlers and preschoolers.",
             TAGS + ["the boy who cried wolf", "boy who cried wolf story", "aesop fables", "fables for kids", "honesty story", "always tell the truth", "never tell lies",
                     "counting to five", "counting sheep", "moral stories for kids"],
             {"nar": NAR, "boy": ("en-US-EricNeural", "+4%", "+28Hz"), "farmer": (GUY, "-8%", "-10Hz"), "granny": (ARIA, "-6%", "-16Hz"), "mum": (ARIA, "+2%", "+6Hz")}, lang=lang)
    t.bubble_tint = {"boy": "#DCEBFF", "farmer": "#E3F2D4", "granny": "#FFE0EA", "mum": "#FFE8D2"}
    t.cover = dict(bg="meadow", title=("THE BOY WHO", "CRIED WOLF"), size=100, gap=100, props=[],
                   actors=[("boy", "girl", 430, 722, 1.5, 1, "scared", dict(BW_BOY, hold=None)), ("sheep", "sheep", 720, 730, 1.15, -1, "scared", {}), ("wolf", "wolf", 960, 722, 1.4, -1, "sly", BW_WOLF)])
    _intro(t, ("THE BOY WHO", "CRIED WOLF"), "Today's story is... The Boy Who Cried Wolf!")

    # ---------------------------------------------------------------- 1 a little shepherd boy and his five sheep
    s = t.scene("A little shepherd", "meadow_dawn", mood="happy", title="A little shepherd")
    _bw_village(s, (230, 470))
    s.actor("boy", "girl", -170, BW_Y, 1.0, face=1, **BW_BOY)
    _bw_sheep(s, face=-1)
    s.nar("Once upon a time, a little shepherd boy lived near a village.", ("walk", "boy", 560, BW_Y, {"fit": True, "pose": "walk"}), ("pose", "boy", "wave", {"at": -1.0}))
    s.nar("Every day, he took his sheep to a big, green hill.", ("face", "boy", 1), ("pose", "boy", "happy", {"at": 0.3}), *[("hop", "sh%d" % (i + 1), {"at": 1.4 + 0.3 * i}) for i in range(5)])
    s.nar("He loved his sheep, and he counted them every day.", ("pose", "boy", "proud", {"at": 0.3}), *[("pose", "sh%d" % (i + 1), "happy", {"at": 1.0}) for i in range(5)], ("fx", "hearts", "boy", 0, {"at": 1.2, "dur": 2.6}), tail=0.3)
    s.nar("One, two, three, four, five!", ("pose", "boy", "talk"), *[("fx", "mark", BW_SX[i], 500, {"at": BW_COUNT1[lang][i], "dur": 1.6, "text": str(i + 1), "color": BW_MARK[i]}) for i in range(5)],
          *[("hop", "sh%d" % (i + 1), {"at": BW_COUNT1[lang][i]}) for i in range(5)], ("sfx", "baa", {"at": 0.6, "gain": 0.35}), ("sfx", "baa", {"at": 1.9, "gain": 0.3}), tail=0.5)
    s.nar("Their names were Fluffy, Snowy, Cloud, Cotton and Woolly.", ("pose", "boy", "talk"), *[("hop", "sh%d" % (i + 1), {"at": "%d%%" % pc}) for i, pc in enumerate((6, 26, 44, 60, 82) if lang == "en" else (14, 32, 48, 63, 82))],
          ("sfx", "baa", {"at": 1.2, "gain": 0.3}), ("sfx", "baa", {"at": 3.0, "gain": 0.3}), tail=0.5)

    # ---------------------------------------------------------------- 2 a very boring day
    s = t.scene("A boring day", "meadow", mood="calm", title="A boring day")
    _bw_sheep(s)
    s.actor("boy", "girl", 560, BW_Y, 1.0, face=1, **BW_BOY)
    s.nar("But some days were very, very boring.", ("pose", "boy", "tired"), ("sfx", "yawn", {"at": 1.0}))
    s.nar("The boy sat on the hill. He watched the sheep. Nothing happened. Nothing at all!", ("pose", "boy", "sit", {"at": 0.4}), ("cam", 700, 400, 1.08, {"at": 0.4, "dur": 3.0}),
          *[("pose", "sh%d" % (i + 1), "eat", {"at": 0.6}) for i in range(5)], tail=0.4)
    s.say("boy", "I am so bored! I want to have some fun!", ("pose", "boy", "sad"), ("cam", 640, 360, 1.0, {"at": 0.0, "dur": 0.8}), tail=0.4)
    s.nar("Then the boy had a naughty idea.", ("pose", "boy", "sly", {"at": 0.4}), ("fx", "mark", "boy", -30, {"at": 1.2, "dur": 2.2, "text": "!", "color": "#F2A93B"}), ("sfx", "ding", {"at": 1.2, "gain": 0.5}), tail=0.5)

    # ---------------------------------------------------------------- 3 Wolf! Wolf!
    s = t.scene("Wolf! Wolf!", "meadow", mood="tense", title="Wolf! Wolf!")
    _bw_sheep(s)
    s.actor("boy", "girl", 560, BW_Y, 1.0, face=-1, **BW_BOY)
    s.wait(0.1, ("pose", "boy", "sly"))
    s.say("boy", "Wolf! Wolf! A wolf is eating my sheep! Help! Help!", ("pose", "boy", "scared"), ("cam", 560, 420, 1.25, {"at": 0.0, "dur": 0.6}),
          ("fx", "burst", 560, 190, {"at": 0.0, "dur": 1.7, "text": "WOLF!", "color": "#E2362F"}), ("hop", "boy", {"at": "30%"}), ("hop", "boy", {"at": "60%"}), tail=0.5)
    s.nar("But there was no wolf! It was only a joke.", ("cam", 640, 360, 1.0, {"at": 0.0, "dur": 1.0}), ("pose", "boy", "laugh", {"at": 0.6}), ("hop", "boy", {"at": 1.4}),
          *[("pose", "sh%d" % (i + 1), "idle") for i in range(5)], tail=0.5)

    # ---------------------------------------------------------------- 4 the villagers run up the hill
    s = t.scene("Running to help", "meadow", mood="chase", title="Running to help")
    _bw_village(s)
    _bw_folk(s, (360, 560, 760), face=1)
    s.wait(0.1, ("pose", "farmer", "idle"), ("pose", "granny", "sweep"), ("pose", "mum", "idle"))
    s.nar("In the village, the people heard the boy shouting.", *_bw_poses("surprised", at=0.8), *[("fx", "mark", a, -10, {"at": 0.9 + 0.12 * i, "dur": 2.0, "text": "!"}) for i, a in enumerate(("farmer", "granny", "mum"))])
    s.say("farmer", "A wolf! Quick! We must help the boy!", ("pose", "farmer", "scared"), ("hop", "farmer", {"at": "50%"}), tail=0.3)
    s.nar("They ran up the hill as fast as they could.", ("walk", "farmer", 1500, BW_Y, {"fit": True, "pose": "run"}), ("walk", "granny", 1560, BW_Y, {"fit": True, "pose": "run"}),
          ("walk", "mum", 1620, BW_Y, {"fit": True, "pose": "run"}), ("fx", "speed", "farmer", 0, {"dur": 6.0, "dir": 1}), tail=0.2)

    # ---------------------------------------------------------------- 5 just a joke
    s = t.scene("Just a joke", "meadow", mood="sneaky", title="Just a joke")
    _bw_sheep(s)
    _bw_folk(s, (-180, -300, -420), face=1)
    s.actor("boy", "girl", 660, BW_Y, 1.0, face=-1, **BW_BOY)
    s.wait(0.1, ("pose", "boy", "laugh"))
    s.nar("The villagers ran and ran. At last, they came to the hill.", ("walk", "farmer", 170, BW_Y, {"fit": True, "pose": "run"}), ("walk", "granny", 330, BW_Y, {"fit": True, "pose": "run"}),
          ("walk", "mum", 490, BW_Y, {"fit": True, "pose": "run"}), tail=0.2)
    s.nar("They looked, and they looked. But there was no wolf!", *_bw_poses("think"), ("face", "farmer", 1), ("pose", "boy", "laugh"), ("fx", "mark", "farmer", -10, {"at": 0.8, "dur": 2.4, "text": "?"}), tail=0.3)
    s.say("boy", "Ha, ha, ha! I tricked you! There is no wolf!", ("pose", "boy", "laugh"), ("hop", "boy", {"at": "35%"}), ("hop", "boy", {"at": "70%"}), tail=0.3)
    s.say("farmer", "That was not funny! You must not tell lies!", ("pose", "farmer", "angry"), ("fx", "burst", "farmer", -60, {"at": "20%", "dur": 1.7, "text": "GRR!", "color": "#E2362F", "size": 0.7}), tail=0.3)
    s.say("granny", "A good shepherd always tells the truth!", ("pose", "granny", "angry"), ("pose", "mum", "angry"), ("pose", "boy", "sad", {"at": "40%"}), tail=0.5)

    # ---------------------------------------------------------------- 6 the same joke again
    s = t.scene("Again!", "meadow", mood="sneaky", title="Again!")
    _bw_sheep(s)
    s.actor("boy", "girl", 660, BW_Y, 1.0, face=-1, **BW_BOY)
    _bw_folk(s, (-180, -300, -420), face=1)
    s.wait(0.1, ("pose", "boy", "tired"))
    s.nar("The next day, the boy was bored again. Naughty idea! He shouted once more.", ("pose", "boy", "sly", {"at": 2.2}), ("sfx", "yawn", {"at": 0.6, "gain": 0.7}), tail=0.3)
    s.say("boy", "Wolf! Wolf! Help! Help!", ("pose", "boy", "scared"), ("cam", 560, 420, 1.25, {"at": 0.0, "dur": 0.6}), ("fx", "burst", 560, 190, {"at": 0.0, "dur": 1.7, "text": "WOLF!", "color": "#E2362F"}),
          ("hop", "boy", {"at": "40%"}), tail=0.4)
    s.nar("The villagers ran up the hill again.", ("cam", 640, 360, 1.0, {"at": 0.0, "dur": 0.8}), ("pose", "boy", "laugh", {"at": 0.4}), ("walk", "farmer", 170, BW_Y, {"at": 0.2, "fit": True, "pose": "run"}),
          ("walk", "granny", 330, BW_Y, {"at": 0.2, "fit": True, "pose": "run"}), ("walk", "mum", 490, BW_Y, {"at": 0.2, "fit": True, "pose": "run"}), tail=0.2)
    s.say("boy", "Ha, ha, ha! I tricked you again!", ("pose", "boy", "laugh"), ("hop", "boy", {"at": "50%"}), tail=0.3)
    s.say("farmer", "No more lies! Next time, we will not come!", *_bw_poses("angry"), ("fx", "burst", "farmer", -60, {"at": "20%", "dur": 1.7, "text": "GRR!", "color": "#E2362F", "size": 0.7}), tail=0.5)
    s.nar("The villagers went home. They were very, very cross.", ("face", "farmer", -1), ("face", "granny", -1), ("face", "mum", -1), ("walk", "farmer", -300, BW_Y, {"at": 0.3, "fit": True, "pose": "walk"}),
          ("walk", "granny", -420, BW_Y, {"at": 0.3, "fit": True, "pose": "walk"}), ("walk", "mum", -540, BW_Y, {"at": 0.3, "fit": True, "pose": "walk"}), ("pose", "boy", "sad", {"at": 1.6}), tail=0.3)

    # ---------------------------------------------------------------- 7 a real wolf comes out of the forest
    s = t.scene("A real wolf", "meadow_dusk", mood="tense", title="A real wolf")
    _bw_sheep(s, BW_DX, face=-1)
    s.actor("boy", "girl", BW_BX, BW_Y, 1.0, face=1, **BW_BOY)
    s.actor("wolf", "wolf", 1600, 716, 1.0, face=-1, **BW_WOLF)
    s.nar("That evening, a real wolf came out of the dark forest.", ("pose", "boy", "idle"), ("walk", "wolf", 1230, 716, {"at": 0.8, "dur": 3.0, "pose": "walk"}), ("pose", "wolf", "sly", {"at": 3.9}), ("sfx", "howl", {"at": 0.6, "gain": 0.45}), ("cam", 900, 420, 1.1, {"at": 0.6, "dur": 3.0}))
    s.nar("The sheep saw the wolf. They were scared!", *[("pose", "sh%d" % (i + 1), "scared", {"at": 0.5 + 0.1 * i}) for i in range(5)], ("sfx", "baa", {"at": 1.0, "gain": 0.4}), ("sfx", "baa", {"at": 1.6, "gain": 0.35}),
          ("sfx", "baa", {"at": 2.2, "gain": 0.3}), ("fx", "mark", BW_DX[4], 500, {"at": 0.6, "dur": 2.4, "text": "!"}), tail=0.3)
    s.nar("The boy was scared, too. His knees shook and shook!", ("pose", "boy", "scared", {"at": 0.4}), ("fx", "sweat", "boy", 0, {"at": 0.8, "dur": 4.0}), ("cam", 760, 400, 1.0, {"at": 0.4, "dur": 1.2}), tail=0.4)

    # ---------------------------------------------------------------- 8 a real call for help
    s = t.scene("Help!", "meadow_dusk", mood="chase", title="Help!")
    _bw_sheep(s, BW_DX, face=-1)
    s.actor("boy", "girl", BW_BX, BW_Y, 1.0, face=-1, **BW_BOY)
    s.actor("wolf", "wolf", 1230, 716, 1.0, face=-1, **BW_WOLF)
    s.wait(0.1, ("pose", "boy", "scared"), ("pose", "wolf", "angry"), *[("pose", "sh%d" % (i + 1), "scared") for i in range(5)], ("cam", 760, 400, 1.0, {"at": 0.0, "dur": 0.05}))
    s.say("boy", "Wolf! Wolf! A real wolf! Please help me!", ("pose", "boy", "scared"), ("cam", BW_BX, 430, 1.25, {"at": 0.0, "dur": 0.6}), ("fx", "burst", BW_BX, 190, {"at": 0.0, "dur": 1.7, "text": "HELP!", "color": "#E2362F"}),
          ("hop", "boy", {"at": "40%"}), ("walk", "wolf", 1150, 716, {"at": 0.0, "speed": 40, "pose": "walk"}), tail=0.4)

    # ---------------------------------------------------------------- 9 nobody comes
    s = t.scene("Nobody came", "meadow_dusk", mood="calm", title="Nobody came")
    _bw_village(s)
    _bw_folk(s, (330, 530, 730), face=1)
    s.wait(0.1, ("pose", "farmer", "think"), ("pose", "granny", "idle"), ("pose", "mum", "idle"), ("cam", 640, 400, 1.08, {"at": 0.0, "dur": 0.05}))
    s.say("farmer", "Listen. It is the boy again.", ("pose", "farmer", "talk"), ("face", "granny", 1), tail=0.3)
    s.say("mum", "He is only joking. He always tells lies.", ("pose", "mum", "shrug"), ("pose", "granny", "shrug", {"at": "50%"}), tail=0.3)
    s.say("granny", "Let us stay at home.", ("pose", "granny", "talk"), ("face", "farmer", -1), tail=0.4)
    s.nar("So nobody came to help.", ("pose", "farmer", "shrug", {"at": 0.2}), ("pose", "granny", "idle", {"at": 0.4}), *_bw_poses("sad", ids=("farmer", "mum"), at=1.0), tail=0.6)

    # ---------------------------------------------------------------- 10 the wolf chases the sheep away
    s = t.scene("All alone", "meadow_dusk", mood="chase", title="All alone")
    _bw_sheep(s, BW_DX, face=-1)
    s.actor("boy", "girl", BW_BX, BW_Y, 1.0, face=-1, **BW_BOY)
    s.actor("wolf", "wolf", 1150, 716, 1.0, face=-1, **BW_WOLF)
    s.wait(0.1, ("pose", "boy", "scared"), *[("pose", "sh%d" % (i + 1), "scared") for i in range(5)])
    s.nar("The wolf ran at the sheep. Away they ran, into the dark forest!", ("sfx", "howl", {"at": 0.2, "gain": 0.5}),
          *[("walk", "sh%d" % (5 - i), -260 - 90 * i, BW_SY[4 - i], {"at": 0.5 + 0.12 * i, "fit": True, "pose": "run"}) for i in range(5)],
          ("walk", "wolf", -420, 716, {"at": 1.2, "fit": True, "pose": "run"}), ("sfx", "baa", {"at": 1.0, "gain": 0.4}), ("sfx", "baa", {"at": 1.9, "gain": 0.35}),
          ("cam", BW_BX, 420, 1.0, {"at": 0.2, "dur": 2.0}), tail=0.3)
    s.nar("Now the boy was all alone. He sat down and cried.", ("pose", "boy", "sad", {"at": 0.4}), ("cam", BW_BX, 440, 1.2, {"at": 0.4, "dur": 1.6}), tail=0.4)
    s.say("boy", "Oh no! My sheep! Why did nobody come to help me?", ("pose", "boy", "sad"), tail=0.6)

    # ---------------------------------------------------------------- 11 a lesson
    s = t.scene("A lesson", "sunset", mood="calm", title="A lesson")
    s.actor("boy", "girl", 780, BW_Y, 1.0, face=-1, **BW_BOY)
    s.actor("farmer", "girl", -200, BW_Y, 1.0, face=1, **BW_FARMER)
    s.wait(0.1, ("pose", "boy", "sad"))
    s.nar("Later, the old farmer came to find the boy.", ("walk", "farmer", 440, BW_Y, {"fit": True, "pose": "walk"}), ("pose", "farmer", "happy", {"at": -0.6}))
    s.say("boy", "I shouted for help, but nobody came!", ("pose", "boy", "sad"), ("pose", "farmer", "think", {"at": "60%"}), tail=0.3)
    s.say("farmer", "When you tell lies, nobody believes you. Not even when you tell the truth.", ("pose", "farmer", "talk"), ("hop", "farmer", {"at": "60%"}), tail=0.3)
    s.say("boy", "I am very sorry. I will never tell lies again. I promise!", ("pose", "boy", "sad"), ("pose", "boy", "happy", {"at": "75%"}), tail=0.3)
    s.say("farmer", "Good. Come, let us find your sheep.", ("pose", "farmer", "happy"), ("fx", "hearts", "farmer", 0, {"at": "40%", "dur": 2.6}), tail=0.5)

    # ---------------------------------------------------------------- 12 the sheep are found
    s = t.scene("The sheep are safe", "forest_dusk", mood="calm", title="The sheep are safe")
    _bw_sheep(s, BW_FX, face=-1)
    s.actor("boy", "girl", -170, BW_Y, 1.0, face=1, **BW_BOY)
    s.actor("farmer", "girl", -300, BW_Y, 1.0, face=1, **BW_FARMER)
    s.wait(0.1, *[("pose", "sh%d" % (i + 1), "scared") for i in range(5)])
    s.nar("They walked into the forest. They looked and looked.", ("walk", "boy", 380, BW_Y, {"fit": True, "pose": "walk"}), ("walk", "farmer", 240, BW_Y, {"fit": True, "pose": "walk"}), tail=0.2)
    s.nar("At last, they found the sheep. Hooray!", ("pose", "boy", "cheer", {"at": 0.6}), ("pose", "farmer", "cheer", {"at": 0.6}), *[("pose", "sh%d" % (i + 1), "happy", {"at": 0.8}) for i in range(5)],
          ("sfx", "baa", {"at": 0.9, "gain": 0.35}), ("sfx", "baa", {"at": 1.4, "gain": 0.3}), ("fx", "sparkle", 880, 520, {"at": 0.7, "dur": 3.0, "r": 300}), tail=0.3)
    s.nar("One, two, three, four, five! All the sheep were safe.", ("pose", "boy", "happy"), *[("fx", "mark", BW_FX[i], 470, {"at": BW_COUNT2[lang][i], "dur": 1.6, "text": str(i + 1), "color": BW_MARK[i]}) for i in range(5)],
          *[("hop", "sh%d" % (i + 1), {"at": BW_COUNT2[lang][i]}) for i in range(5)], ("fx", "hearts", "boy", 0, {"at": 3.0, "dur": 3.0}), tail=0.5)

    # ---------------------------------------------------------------- 13 saying sorry
    s = t.scene("Saying sorry", "meadow", mood="calm", title="Saying sorry")
    _bw_village(s, (230, 470))
    _bw_folk(s, (800, 930, 1060), face=-1)
    s.actor("boy", "girl", -170, BW_Y, 1.0, face=1, **BW_BOY)
    s.wait(0.1, *_bw_poses("idle"))
    s.nar("The next day, the boy went to the village.", ("walk", "boy", 560, BW_Y, {"fit": True, "pose": "walk"}), ("pose", "boy", "sad", {"at": -0.7}), tail=0.3)
    s.say("boy", "I am sorry I told lies. I will always tell the truth now.", ("pose", "boy", "sad"), ("pose", "boy", "idle", {"at": "80%"}), tail=0.3)
    s.say("granny", "We forgive you, little shepherd.", ("pose", "granny", "happy"), ("fx", "hearts", "granny", 0, {"at": "40%", "dur": 2.4}), tail=0.3)
    s.say("mum", "Thank you for saying sorry.", ("pose", "mum", "happy"), ("pose", "boy", "happy", {"at": "50%"}), tail=0.3)
    s.say("farmer", "Now go and play with your sheep. They miss you!", ("pose", "farmer", "happy"), ("hop", "boy", {"at": "70%"}), tail=0.4)
    s.nar("The boy smiled a big, big smile.", ("pose", "boy", "cheer", {"at": 0.3}), ("fx", "sparkle", 560, 440, {"at": 0.5, "dur": 3.0, "r": 240}), tail=0.4)

    # ---------------------------------------------------------------- 14 a new day
    s = t.scene("Always the truth", "meadow_dawn", mood="triumph", title="Always the truth")
    _bw_village(s, (230, 470))
    _bw_sheep(s)
    s.actor("boy", "girl", 560, BW_Y, 1.0, face=-1, **BW_BOY)
    _bw_folk(s, (130, 260, 390), face=1)
    s.wait(0.1, ("pose", "boy", "happy"))
    s.nar("From that day on, the boy always told the truth.", ("pose", "boy", "proud", {"at": 0.3}), ("fx", "sparkle", 560, 440, {"at": 0.6, "dur": 3.0, "r": 240}), tail=0.3)
    s.nar("And the villagers always believed him.", *_bw_poses("wave", at=0.3), ("pose", "boy", "wave", {"at": 0.3}), ("fx", "hearts", "boy", 0, {"at": 0.6, "dur": 3.0}), ("fx", "confetti", 0, 0, {"at": 0.8, "dur": 90.0}), tail=0.6)
    s.nar("Little ones, is it good to tell lies? Say it with me: no, no, no!", ("pose", "boy", "talk", {"at": 0.3}), ("fx", "mark", "boy", -30, {"at": 1.4, "dur": 3.2, "text": "?", "color": "#3E8EDE"}), tail=0.2)
    s.wait(2.4, ("pose", "boy", "wave"), ("hop", "boy", {"at": 0.4}), ("hop", "boy", {"at": 1.2}))
    s.nar("That is right! We always tell the truth!", ("pose", "boy", "cheer"), *_bw_poses("cheer", at=0.2), ("fx", "sparkle", 560, 440, {"at": 0.3, "dur": 3.0, "r": 260}), tail=0.6)

    _outro(t, "Remember, little ones: always tell the truth. Then people will believe you when you really need their help!", caption="Always tell the truth!")
    return t


# ================================================================================================ the wolf and the seven little goats
# A gentle telling of the Grimm tale: the wolf gets into the house, but the little goats hide and nobody is eaten; the youngest hides in the big
# clock, Mama comes home, and together they chase the sleepy wolf away. The seven kids wear the seven colours (count them and name the colours).
SG_COL = [("k1", "#E2362F"), ("k2", "#F28C28"), ("k3", "#FFD21F"), ("k4", "#3DB54A"), ("k5", "#3E8EDE"), ("k6", "#8E5BD6"), ("k7", "#FF7FB5")]
SG_X = [250, 360, 470, 580, 690, 800, 910]                                   # the kids side by side in the room
SG_Y, SG_K, SG_MK = 652, 0.74, 1.0
SG_MAMA = dict(fur="#FBF6EA", scarf="#C0398A", horns=0.9)
SG_HOUSE = dict(wall="#FFF1D0", roof="#C0398A")
SG_DOOR = (905, 606)


def _sg_kid(i):
    return dict(fur="#FBF6EA", scarf=SG_COL[i][1], horns=0.45)


def _sg_kids(s, xs=SG_X, y=SG_Y, show=True, face=1):
    for i, (kid, _) in enumerate(SG_COL):
        s.actor(kid, "goat", xs[i], y + (i % 2) * 6, SG_K, face=face, show=show, **_sg_kid(i))


def _sg_count(prefix_at=0.25, step=0.1, xs=SG_X, y=SG_Y):
    """The numbers 1..7 pop up over the kids one after the other (as fractions of the line)."""
    acts = []
    for i, (kid, _) in enumerate(SG_COL):
        at = "%d%%" % int(100 * (prefix_at + step * i))
        acts += [("fx", "mark", xs[i], y - 150, {"at": at, "dur": 1.6, "text": str(i + 1)}), ("hop", kid, {"at": at})]
    return acts


def _sg_poses(pose, at=0.0):
    return [("pose", kid, pose, {"at": at}) for kid, _ in SG_COL]


def wolf_seven_goats(lang="en"):
    t = Tale("tale-wolf-and-seven-little-goats", "The Wolf and the Seven Little Goats | Fairy Tale Story for Kids | Bibi Buzz TV",
             "Knock, knock! Who is at the door? Watch the classic fairy tale of the Wolf and the Seven Little Goats: Mama Goat goes to the market and tells her seven little goats "
             "never to open the door. The sneaky wolf tries a deep voice, then a soft voice, then white paws... Can the little goats stay safe? Count the seven little goats from "
             "one to seven, name the colors of their scarves, and learn why we never open the door to strangers. A gentle, colorful animated story in simple English for toddlers "
             "and preschoolers.",
             TAGS + ["the wolf and the seven little goats", "wolf and seven goats", "seven little goats", "grimm fairy tales", "stranger danger for kids", "counting to seven",
                     "learn colors", "do not open the door", "safety story for kids"],
             {"nar": NAR, "mama": (ARIA, "-4%", "+0Hz"), "wolf": ("en-US-ChristopherNeural", "-10%", "-24Hz"), "wolfs": ("en-US-AndrewNeural", "-8%", "+40Hz"),
              "k1": (ANA, "+2%", "+20Hz"), "k3": (ANA, "+4%", "+30Hz"), "k5": (ANA, "+0%", "+12Hz"), "k7": (ANA, "+6%", "+36Hz")}, lang=lang)
    t.bubble_tint = {"mama": "#FBE3F1", "wolf": "#E8ECF6", "wolfs": "#E8ECF6", "k1": "#FFE0DE", "k3": "#FFF5C8", "k5": "#DDEBFF", "k7": "#FFE3F1"}
    t.cover = dict(bg="meadow", title=("THE WOLF AND THE", "SEVEN LITTLE GOATS"), size=96, gap=100, props=[],
                   actors=[("mama", "goat", 300, 714, 1.05, 1, "happy", SG_MAMA)] +
                          [(kid, "goat", 460 + 70 * i, 724 + (i % 2) * 6, 0.62, 1, "cheer", _sg_kid(i)) for i, (kid, _) in enumerate(SG_COL[:5])] +
                          [("wolf", "wolf", 1110, 716, 1.05, -1, "sly", WOLF)])
    _intro(t, ("THE WOLF AND THE", "SEVEN LITTLE GOATS"), "Today's story is... The Wolf and the Seven Little Goats!")

    # ---------------------------------------------------------------- 1 seven little goats
    s = t.scene("Seven little goats", "room", mood="happy", title="Seven little goats")
    s.actor("mama", "goat", 1090, 646, SG_MK, face=-1, **SG_MAMA)
    _sg_kids(s)
    s.nar("Once upon a time, a mama goat lived in a cozy little house, with her seven little goats.", ("pose", "mama", "happy"), *_sg_poses("happy"),
          ("fx", "hearts", "mama", 0, {"at": "50%", "dur": 3.0}))
    s.nar("Let us count them together! One, two, three, four, five, six, seven!", *_sg_count(0.3, 0.095))
    s.nar("Every little goat had a scarf of a different color. Red, orange, yellow, green, blue, purple, and pink!",
          *[("hop", kid, {"at": "%d%%" % (42 + 8 * i)}) for i, (kid, _) in enumerate(SG_COL)], ("fx", "sparkle", 580, 520, {"at": "40%", "dur": 4.0, "r": 380}))
    s.say("k1", "We love you, Mama!", *_sg_poses("cheer"), ("pose", "mama", "cheer"), ("fx", "hearts", 580, 470, {"at": "30%", "dur": 3.0}), tail=0.5)

    # ---------------------------------------------------------------- 2 mama goes to the market
    s = t.scene("Mama goes to the market", "room", mood="calm", title="Mama goes to the market")
    s.actor("mama", "goat", 1090, 646, SG_MK, face=-1, **SG_MAMA)
    _sg_kids(s)
    s.say("mama", "My dears, I am going to the market, to buy some food.", ("pose", "mama", "talk"), *_sg_poses("idle"))
    s.say("mama", "Do not open the door to anyone! The big gray wolf may come.", ("pose", "mama", "think"), *_sg_poses("surprised", 0.6))
    s.say("mama", "The wolf has a deep, rough voice, and gray paws. Remember!", ("pose", "mama", "talk"))
    s.say("k5", "We will not open the door, Mama!", *_sg_poses("cheer"), ("hop", "k5", {"at": "30%"}))
    s.say("mama", "Good little goats! Bye bye!", ("pose", "mama", "wave"), *_sg_poses("idle"))
    s.nar("And Mama Goat went off to the market.", ("walk", "mama", 1500, 646, {"fit": True, "pose": "walk"}), *_sg_poses("wave"), tail=0.6)

    # ---------------------------------------------------------------- 3 knock, knock: a deep voice
    s = t.scene("Knock, knock!", "meadow", mood="sneaky", title="Knock, knock!")
    s.prop("home", "cottage", 900, 566, 1.05, **SG_HOUSE)
    s.actor("wolf", "wolf", -250, 620, 0.92, face=1, **WOLF)
    for kid, _ in SG_COL:
        s.actor(kid, "goat", SG_DOOR[0], SG_DOOR[1], SG_K, face=-1, show=False, **_sg_kid(0))
    s.nar("Soon, the big gray wolf came to the little house.", ("walk", "wolf", 760, 620, {"fit": True, "pose": "walk"}), ("pose", "wolf", "sly", {"at": "85%"}))
    s.nar("Knock, knock, knock!", ("sfx", "knock", {"at": 0.15}), ("pose", "wolf", "knock"))
    s.say("wolf", "Open the door, my children! It is your mama!", ("pose", "wolf", "sly"))
    s.say("k1", "No! You are not our mama! Our mama has a soft, sweet voice!", ("pose", "wolf", "surprised"), ("fx", "mark", "wolf", 0, {"at": "40%", "dur": 1.8, "text": "!"}))
    s.say("k3", "Your voice is deep and rough. Go away, wolf!", ("pose", "wolf", "angry"))
    s.nar("The wolf stamped his feet, and off he went.", ("pose", "wolf", "angry"), ("walk", "wolf", -250, 620, {"at": "35%", "speed": 300}), tail=0.5)

    # ---------------------------------------------------------------- 4 a sweet, soft voice
    s = t.scene("A sweet, soft voice", "forest", mood="sneaky", title="A sweet, soft voice")
    s.actor("wolf", "wolf", 1500, 640, 0.95, face=-1, **WOLF)
    s.nar("The wolf ran into the forest, and he thought and thought.", ("walk", "wolf", 640, 640, {"fit": True}), ("pose", "wolf", "think", {"at": -1.0}))
    s.say("wolf", "Hmm... I need a soft, sweet voice, just like Mama Goat.", ("pose", "wolf", "think"))
    s.nar("So he ate a big spoonful of sweet honey. Gulp! And his voice became soft and sweet.", ("pose", "wolf", "eat", {"at": "20%"}), ("sfx", "gulp", {"at": "45%"}),
          ("fx", "sparkle", "wolf", 0, {"at": "55%", "dur": 3.0, "r": 140}), ("pose", "wolf", "happy", {"at": "60%"}))
    s.say("wolf", "La, la, la! Now I sound just like Mama! Hee, hee!", ("pose", "wolf", "laugh"), ("hop", "wolf", {"at": "40%"}), voice="wolfs", tail=0.5)

    # ---------------------------------------------------------------- 5 show us your paws
    s = t.scene("Show us your paws", "meadow", mood="sneaky", title="Show us your paws!")
    s.prop("home", "cottage", 900, 566, 1.05, **SG_HOUSE)
    s.actor("wolf", "wolf", -250, 620, 0.92, face=1, **WOLF)
    s.nar("Back he came to the little house. Knock, knock, knock!", ("walk", "wolf", 760, 620, {"fit": True}), ("sfx", "knock", {"at": -1.2}), ("pose", "wolf", "knock", {"at": -1.2}))
    s.say("wolf", "Open the door, my children! It is your mama!", ("pose", "wolf", "sly"), voice="wolfs")
    s.say("k5", "Your voice is soft... but show us your paw first!", ("pose", "wolf", "think"))
    s.nar("The wolf put his paw on the window. It was gray!", ("pose", "wolf", "wave"), ("fx", "mark", 820, 330, {"at": "70%", "dur": 1.8, "text": "!"}))
    s.say("k7", "Gray paws! You are not our mama! Go away, wolf!", ("pose", "wolf", "angry"))
    s.nar("Grr! The wolf was very cross, and off he went again.", ("pose", "wolf", "angry"), ("walk", "wolf", -250, 620, {"at": "40%", "speed": 300}), tail=0.5)

    # ---------------------------------------------------------------- 6 white paws
    s = t.scene("White paws", "meadow_open", mood="sneaky", title="White paws")
    s.actor("wolf", "wolf", 1500, 640, 0.95, face=-1, **WOLF)
    s.nar("The wolf went to the mill, and he dipped his paws in white flour. Poof!", ("walk", "wolf", 640, 640, {"fit": True}), ("pose", "wolf", "sly", {"at": -1.4}),
          ("fx", "poof", "wolf", 0, {"at": -0.9, "dur": 1.4}))
    s.say("wolf", "Hee, hee, hee! Now my paws are white, just like Mama's!", ("pose", "wolf", "laugh"), ("fx", "sparkle", "wolf", 0, {"at": "30%", "dur": 2.6, "r": 120}), voice="wolfs", tail=0.5)

    # ---------------------------------------------------------------- 7 the door opens
    s = t.scene("The door opens", "meadow", mood="tense", title="The door opens")
    s.prop("home", "cottage", 900, 566, 1.05, **SG_HOUSE)
    s.actor("wolf", "wolf", -250, 620, 0.92, face=1, **WOLF)
    s.nar("For the third time: knock, knock, knock!", ("walk", "wolf", 760, 620, {"fit": True}), ("sfx", "knock", {"at": -1.0}), ("pose", "wolf", "knock", {"at": -1.0}))
    s.say("wolf", "Open the door, my children! It is your mama! Look at my white paws!", ("pose", "wolf", "wave"), voice="wolfs")
    s.say("k1", "A soft voice, and white paws! It is Mama!", ("pose", "wolf", "sly"))
    s.nar("And the little goats opened the door. But it was not Mama. It was the wolf!", ("set", "home", "door", 1.0, {"at": "35%", "dur": 1.0}),
          ("fx", "mark", 900, 330, {"at": "70%", "dur": 2.0, "text": "!"}), ("walk", "wolf", SG_DOOR[0] - 10, SG_DOOR[1], {"at": "78%", "speed": 220}),
          ("hide", "wolf", {"at": -0.3}), tail=0.4)

    # ---------------------------------------------------------------- 8 hide, little goats
    s = t.scene("Hide, little goats!", "room", mood="chase", title="Hide, little goats!")
    s.prop("bed", "bed", 330, 650, 1.0, size="big").prop("wd", "wardrobe", 760, 640, 1.0, door=0.0).prop("clk", "clock", 1090, 650, 0.95, h=3.0, mn=0.0)
    _sg_kids(s, xs=[300, 400, 500, 600, 700, 800, 900])
    s.actor("wolf", "wolf", -250, 640, 0.95, face=1, **WOLF)
    s.nar("Oh no! The little goats ran to hide, as fast as they could!", *_sg_poses("scared"), ("fx", "mark", 600, 470, {"at": "15%", "dur": 1.8, "text": "!"}))
    s.nar("Under the bed, inside the wardrobe, behind the curtains... and the littlest goat hid inside the big clock!",
          ("set", "wd", "door", 1.0, {"at": "20%", "dur": 0.6}),
          *[("walk", kid, x, SG_Y, {"at": "%d%%" % (5 + 9 * i), "speed": 420, "pose": "run"}) for i, (kid, x) in enumerate(zip([c[0] for c in SG_COL[:6]], (330, 330, 760, 760, 560, 1180)))],
          *[("hide", kid, {"at": "%d%%" % (12 + 9 * i)}) for i, (kid, _) in enumerate(SG_COL[:6])],
          ("set", "wd", "door", 0.0, {"at": "72%", "dur": 0.5}),
          ("walk", "k7", 1090, SG_Y, {"at": "78%", "speed": 420, "pose": "run"}), ("hide", "k7", {"at": "90%"}), ("fx", "sparkle", 1090, 420, {"at": "90%", "dur": 1.6, "r": 90}))
    s.say("wolf", "Where are you, little goats? I will find you!", ("walk", "wolf", 560, 640, {"at": 0.0, "speed": 260}), ("pose", "wolf", "sly"))
    s.nar("He looked under the bed. Nobody! He looked in the wardrobe. Nobody!", ("walk", "wolf", 380, 640, {"at": 0.2, "speed": 260}), ("pose", "wolf", "think", {"at": "35%"}),
          ("walk", "wolf", 700, 640, {"at": "55%", "speed": 260}), ("pose", "wolf", "shrug", {"at": "88%"}))
    s.nar("He looked everywhere, but he could not find a single goat!", ("pose", "wolf", "angry"), ("fx", "dizzy", "wolf", 0, {"at": "40%", "dur": 2.4}))
    s.say("wolf", "Yawn... I am so tired. I will have a little nap outside.", ("pose", "wolf", "tired"), ("sfx", "yawn", {"at": 0.1}),
          ("walk", "wolf", -250, 640, {"at": "60%", "speed": 200, "pose": "walk"}), tail=0.5)

    # ---------------------------------------------------------------- 9 mama comes home
    s = t.scene("Mama comes home", "meadow", mood="calm", title="Mama comes home")
    s.prop("home", "cottage", 900, 566, 1.05, door=1.0, **SG_HOUSE)
    s.prop("tree", "bigtree", 260, 610, 0.9)
    s.actor("wolf", "wolf", 330, 650, 0.92, face=1, **WOLF)
    s.actor("mama", "goat", -200, 640, SG_MK, face=1, **SG_MAMA)
    _sg_kids(s, xs=[SG_DOOR[0]] * 7, y=SG_DOOR[1], show=False, face=-1)
    s.wait(0.2, ("pose", "wolf", "nap"), ("fx", "zzz", "wolf", 0, {"at": 0.0, "dur": 30.0}))
    s.nar("Soon, Mama Goat came home from the market.", ("walk", "mama", 720, 640, {"fit": True, "pose": "walk"}), ("sfx", "snore", {"at": 0.4, "gain": 0.4}))
    s.say("mama", "Oh no! The door is open! Where are my little goats?", ("pose", "mama", "scared"), ("fx", "mark", "mama", 0, {"at": "30%", "dur": 1.8, "text": "!"}))
    s.say("k7", "Mama! Mama! I hid inside the big clock!", ("show", "k7", {"at": 0.0}), ("walk", "k7", 800, 640, {"at": 0.1, "speed": 260, "pose": "run"}), ("pose", "mama", "happy", {"at": "50%"}))
    s.nar("One by one, all the little goats came out. Let us count them: one, two, three, four, five, six, seven!",
          *[a for i, (kid, _) in enumerate(SG_COL[:6]) for a in (("show", kid, {"at": "%d%%" % (36 + 9 * i)}),
                                                                   ("walk", kid, 860 + 50 * i if i < 3 else 560 - 50 * (i - 3), 640 + (i % 2) * 6, {"at": "%d%%" % (36 + 9 * i), "speed": 300, "pose": "run"}),
                                                                   ("fx", "mark", 880, 330, {"at": "%d%%" % (36 + 9 * i), "dur": 1.0, "text": str(i + 1)}))],
          ("fx", "mark", 800, 330, {"at": "92%", "dur": 1.4, "text": "7"}), ("hop", "k7", {"at": "92%"}))
    s.say("mama", "My dear little goats! You are all safe!", ("pose", "mama", "cheer"), *_sg_poses("cheer"), ("fx", "hearts", "mama", 0, {"at": "20%", "dur": 3.4}), tail=0.5)

    # ---------------------------------------------------------------- 10 run away, wolf
    s = t.scene("Go away, wolf!", "meadow", mood="triumph", title="Go away, wolf!")
    s.prop("home", "cottage", 900, 566, 1.05, **SG_HOUSE)
    s.prop("tree", "bigtree", 260, 610, 0.9)
    s.actor("wolf", "wolf", 330, 650, 0.92, face=1, **WOLF)
    s.actor("mama", "goat", 720, 640, SG_MK, face=-1, **SG_MAMA)
    _sg_kids(s, xs=[860, 910, 960, 560, 510, 460, 800], y=640, face=-1)
    s.wait(0.2, ("pose", "wolf", "nap"), ("fx", "zzz", "wolf", 0, {"at": 0.0, "dur": 6.0}))
    s.say("mama", "Quick, little goats! Let us make a big, big noise!", ("pose", "mama", "proud"))
    s.nar("The goats stamped their feet, and clapped, and shouted all together:", *_sg_poses("cheer"),
          *[("hop", kid, {"at": "%d%%" % (25 + 9 * i)}) for i, (kid, _) in enumerate(SG_COL)], ("sfx", "thud", {"at": "40%", "gain": 0.6}), ("sfx", "thud", {"at": "70%", "gain": 0.6}))
    s.say("k1", "Go away, wolf! Baa! Baa! Baa!", *_sg_poses("cheer"), ("fx", "burst", 700, 300, {"at": 0.2, "dur": 1.8, "text": "BAA!", "color": "#C0398A"}),
          ("pose", "wolf", "surprised", {"at": "40%"}), ("fx", "mark", "wolf", 0, {"at": "40%", "dur": 1.6, "text": "!"}))
    s.nar("The wolf woke up with a jump! He was so scared that he ran far, far away into the forest, and he never came back!",
          ("pose", "wolf", "scared"), ("hop", "wolf", {"at": 0.1}), ("walk", "wolf", -300, 650, {"at": "25%", "speed": 420, "pose": "run"}), ("fx", "dust", "wolf", 0, {"at": "25%", "dur": 1.2}),
          ("pose", "mama", "cheer", {"at": "70%"}), ("fx", "confetti", 0, 0, {"at": "75%", "dur": 4.0}), tail=0.6)

    # ---------------------------------------------------------------- 11 safe at home
    s = t.scene("Safe at home", "room_night", mood="calm", title="Safe at home")
    s.actor("mama", "goat", 1090, 646, SG_MK, face=-1, **SG_MAMA)
    _sg_kids(s)
    s.nar("That night, Mama Goat and her seven little goats were safe and cozy at home.", ("pose", "mama", "happy"), *_sg_poses("happy"), ("fx", "hearts", 640, 450, {"at": "40%", "dur": 3.2}))
    s.say("mama", "Remember, my dears: never open the door to strangers!", ("pose", "mama", "talk"))
    s.say("k5", "We will remember, Mama! We love you!", *_sg_poses("cheer"), ("pose", "mama", "cheer"), ("fx", "hearts", "mama", 0, {"at": "30%", "dur": 3.0}), tail=0.6)

    _outro(t, "Remember, little ones: never open the door to strangers, and always listen to Mama and Papa.", caption="Never open the door to strangers!")
    return t


# ================================================================================================ the town mouse and the country mouse
# Aesop's fable: the country mouse visits her cousin's grand house in the town, finds a feast, but a cat and a dog chase them twice; she goes home,
# happier with plain seeds in peace. Counting seeds (one to three) and the opposites quiet / noisy.
CM = dict(fur="#C9A27A", belly="#FFF1DC", apron="#7BC67B")                    # the country mouse: brown, a green apron
TM = dict(fur="#B8B8C8", belly="#F6F0F6", bow="#E2362F")                     # the town mouse: gray, a red bow
TCAT = dict(fur="#F5A04A", stripes=True)
TDOG = dict(fur="#C98A52", patch=True)
TM_Y, TM_K = 652, 0.8
TB_X, TB_Y, TB_TOP = 640, 690, 540                                           # the town table: feet, and the top where the mice stand


def town_country_mouse(lang="en"):
    t = Tale("tale-town-mouse-and-country-mouse", "The Town Mouse and the Country Mouse | Fairy Tale Story for Kids | Bibi Buzz TV",
             "Is it better to eat cake with a cat, or seeds in peace? Watch the classic fable of the Town Mouse and the Country Mouse: a little country mouse visits her cousin in "
             "the big town. There is bread, cake, cheese and pie, but there is also a big cat and a noisy dog! Count the seeds from one to three, learn the opposites quiet and "
             "noisy, and find out why there is no place like home. A gentle, colorful animated story in simple English for toddlers and preschoolers.",
             TAGS + ["town mouse and country mouse", "the town mouse and the country mouse", "country mouse", "aesop fables", "fables for kids", "no place like home",
                     "quiet and noisy", "opposites for kids", "counting for kids"],
             {"nar": NAR, "cm": (ANA, "+4%", "+26Hz"), "tm": (ANA, "-2%", "+10Hz"), "cat": ("en-US-EricNeural", "-6%", "-4Hz"), "dog": (GUY, "-6%", "-10Hz")}, lang=lang)
    t.bubble_tint = {"cm": "#E7F6E1", "tm": "#FFE3E3", "cat": "#FFE9D2", "dog": "#F1E3D3"}
    t.cover = dict(bg="meadow", title=("THE TOWN MOUSE AND", "THE COUNTRY MOUSE"), size=92, gap=96, props=[],
                   actors=[("cm", "mouse", 420, 720, 1.25, 1, "cheer", CM), ("tm", "mouse", 640, 722, 1.25, -1, "happy", TM),
                           ("cat", "cat", 1020, 716, 1.2, -1, "sly", TCAT)])
    _intro(t, ("THE TOWN MOUSE AND", "THE COUNTRY MOUSE"), "Today's story is... The Town Mouse and the Country Mouse!")

    # ---------------------------------------------------------------- 1 the country mouse
    s = t.scene("The country mouse", "meadow", mood="happy", title="The country mouse")
    s.prop("tree", "bigtree", 330, 610, 1.0)
    s.actor("cm", "mouse", 420, TM_Y, TM_K, face=1, **CM)
    s.nar("Once upon a time, a little country mouse lived in a cozy hole, under a big tree in the meadow.", ("pose", "cm", "happy"), ("walk", "cm", 620, TM_Y, {"at": "45%", "speed": 160}))
    s.nar("She loved the fresh air, the pretty flowers, and the birds singing in the trees.", ("hop", "cm", {"at": "30%"}), ("fx", "notes", "cm", 0, {"at": "50%", "dur": 3.5}),
          ("fx", "sparkle", 640, 420, {"at": "20%", "dur": 3.5, "r": 300}))
    s.nar("It was always quiet and peaceful in the country. Shh...", ("pose", "cm", "happy"), ("fx", "burst", 640, 300, {"at": "45%", "dur": 1.7, "text": "quiet", "color": "#5B8EE6", "size": 0.6}))
    s.say("cm", "I love my little home!", ("pose", "cm", "cheer"), ("hop", "cm", {"at": "35%"}), ("fx", "hearts", "cm", 0, {"at": "30%", "dur": 3.0}), tail=0.5)

    # ---------------------------------------------------------------- 2 a visitor from the town
    s = t.scene("A visitor from the town", "meadow", mood="happy", title="A visitor from the town")
    s.prop("tree", "bigtree", 330, 610, 1.0)
    s.actor("cm", "mouse", 560, TM_Y, TM_K, face=1, **CM).actor("tm", "mouse", 1500, TM_Y, TM_K, face=-1, **TM)
    s.nar("One day, her cousin came to visit. She was the town mouse, and she lived in the big, busy town.", ("walk", "tm", 760, TM_Y, {"fit": True}), ("pose", "cm", "surprised", {"at": "30%"}))
    s.say("tm", "Hello, cousin! I came all the way from the big town to see you!", ("pose", "tm", "wave"), ("pose", "cm", "happy"))
    s.say("cm", "Welcome, cousin! Come in, and eat dinner with me!", ("pose", "cm", "cheer"), ("hop", "cm", {"at": "40%"}), ("fx", "hearts", 660, 460, {"at": "40%", "dur": 2.6}), tail=0.5)

    # ---------------------------------------------------------------- 3 a simple dinner
    s = t.scene("A simple dinner", "meadow", mood="calm", title="A simple dinner")
    s.prop("tree", "bigtree", 330, 610, 1.0).prop("bsk", "basket", 640, 676, 0.8)
    s.actor("cm", "mouse", 520, TM_Y, TM_K, face=1, **CM).actor("tm", "mouse", 770, TM_Y, TM_K, face=-1, **TM)
    s.nar("The country mouse put out her very best food: some seeds, some corn, and a little piece of apple.", ("pose", "cm", "happy"), ("fx", "sparkle", 640, 600, {"at": "30%", "dur": 3.0, "r": 120}))
    s.nar("Let us count the seeds! One seed, two seeds, three seeds!", *[("fx", "mark", 560 + 80 * i, 520, {"at": "%d%%" % (42 + 18 * i), "dur": 1.5, "text": str(i + 1)}) for i in range(3)],
          ("pose", "cm", "eat", {"at": "40%"}))
    s.say("tm", "Seeds and corn? Is that all? In the town, I eat cake and cheese every day!", ("pose", "tm", "shrug"), ("pose", "cm", "sad", {"at": "60%"}))
    s.say("tm", "Come with me to the town, cousin. I will show you a real dinner!", ("pose", "tm", "wave"))
    s.say("cm", "Cake and cheese? Okay! Let us go!", ("pose", "cm", "cheer"), ("hop", "cm", {"at": "50%"}), tail=0.5)

    # ---------------------------------------------------------------- 4 to the big town
    s = t.scene("To the big town", "meadow_open", mood="happy", title="To the big town")
    s.actor("tm", "mouse", -120, TM_Y, TM_K, face=1, **TM).actor("cm", "mouse", -240, TM_Y, TM_K, face=1, **CM)
    s.nar("So the two mice walked, and walked, and walked, all the way to the big town.", ("walk", "tm", 1500, TM_Y, {"fit": True, "pose": "walk"}), ("walk", "cm", 1380, TM_Y, {"fit": True, "pose": "walk"}),
          ("fx", "notes", 640, 420, {"at": "30%", "dur": 3.0}), tail=0.4)

    # ---------------------------------------------------------------- 5 a grand house
    s = t.scene("A grand house", "ballroom_day", mood="happy", title="A grand house")
    s.prop("tbl", "picnic", TB_X, TB_Y, 1.0, bread=3, plates=1).prop("pie", "pie", TB_X + 160, TB_TOP + 2, 0.9)
    s.actor("tm", "mouse", 470, TB_TOP, TM_K, face=1, zy=900, **TM).actor("cm", "mouse", 560, TB_TOP, TM_K, face=1, zy=900, **CM)
    s.nar("The town mouse lived in a big, grand house.", ("cam", 640, 400, 1.1, {"at": 0.0, "dur": 2.5}), ("pose", "cm", "surprised"))
    s.nar("On the table, there was bread, cake, cheese, and pie! Yum, yum!", ("fx", "sparkle", TB_X, TB_TOP - 40, {"at": "25%", "dur": 3.5, "r": 260}), ("pose", "cm", "cheer", {"at": "40%"}))
    s.say("cm", "Wow! So much food! Thank you, cousin!", ("pose", "cm", "cheer"), ("hop", "cm", {"at": "35%"}))
    s.nar("The two mice began to eat. Munch, munch, munch!", ("pose", "cm", "eat"), ("pose", "tm", "eat"), ("sfx", "munch", {"at": "45%"}), ("sfx", "munch", {"at": "70%"}), ("sfx", "munch", {"at": "92%"}), tail=0.4)

    # ---------------------------------------------------------------- 6 the cat
    s = t.scene("Meow! The cat!", "ballroom_day", mood="chase", title="Meow! The cat!")
    s.prop("tbl", "picnic", TB_X, TB_Y, 1.0, bread=3, plates=1).prop("pie", "pie", TB_X + 160, TB_TOP + 2, 0.9)
    s.actor("tm", "mouse", 470, TB_TOP, TM_K, face=1, zy=900, **TM).actor("cm", "mouse", 560, TB_TOP, TM_K, face=1, zy=900, **CM)
    s.actor("cat", "cat", 1500, 660, 1.0, face=-1, **TCAT)
    s.nar("But just then... a big cat came into the room!", ("pose", "cm", "eat"), ("pose", "tm", "eat"), ("walk", "cat", 1000, 660, {"at": "40%", "speed": 260}),
          ("pose", "tm", "surprised", {"at": "60%"}), ("pose", "cm", "surprised", {"at": "60%"}))
    s.say("cat", "Meow! I smell mice!", ("fx", "burst", 1000, 300, {"at": 0.0, "dur": 1.7, "text": "MEOW!", "color": "#E8832A"}), ("pose", "cat", "sly"),
          ("pose", "cm", "scared"), ("pose", "tm", "scared"), ("fx", "mark", "cm", 0, {"at": 0.3, "dur": 1.6, "text": "!"}))
    s.say("tm", "Run! Run! Hide!", ("pose", "tm", "scared"))
    s.nar("The two mice ran and hid in a tiny hole in the wall. They were shaking!", ("walk", "tm", 120, TB_TOP, {"at": 0.1, "speed": 420, "pose": "run"}),
          ("walk", "cm", 120, TB_TOP, {"at": 0.25, "speed": 420, "pose": "run"}), ("hide", "tm", {"at": "35%"}), ("hide", "cm", {"at": "42%"}),
          ("walk", "cat", 700, 660, {"at": "30%", "speed": 200}), ("pose", "cat", "think", {"at": "70%"}))
    s.say("cat", "Hmm... Nobody here. Meow.", ("pose", "cat", "shrug"), ("walk", "cat", 1500, 660, {"at": "60%", "speed": 240}), tail=0.5)

    # ---------------------------------------------------------------- 7 the dog
    s = t.scene("Woof! The dog!", "ballroom_day", mood="chase", title="Woof! The dog!")
    s.prop("tbl", "picnic", TB_X, TB_Y, 1.0, bread=3, plates=1).prop("pie", "pie", TB_X + 160, TB_TOP + 2, 0.9)
    s.actor("tm", "mouse", 120, TB_TOP, TM_K, face=1, zy=900, show=False, **TM).actor("cm", "mouse", 120, TB_TOP, TM_K, face=1, zy=900, show=False, **CM)
    s.actor("dog", "dog", 1500, 660, 1.05, face=-1, **TDOG)
    s.nar("The two mice crept back to the table, to eat a little more.", ("show", "tm", {"at": 0.1}), ("show", "cm", {"at": 0.2}),
          ("walk", "tm", 470, TB_TOP, {"at": 0.2, "speed": 180}), ("walk", "cm", 560, TB_TOP, {"at": 0.35, "speed": 180}), ("pose", "cm", "eat", {"at": -0.6}), ("pose", "tm", "eat", {"at": -0.6}))
    s.nar("But then, a big dog came running in! Woof, woof, woof! It was so noisy!", ("walk", "dog", 980, 660, {"at": "25%", "speed": 340, "pose": "run"}),
          ("fx", "burst", 980, 300, {"at": "60%", "dur": 1.7, "text": "WOOF!", "color": "#8B5A2B"}), ("pose", "cm", "scared", {"at": "60%"}), ("pose", "tm", "scared", {"at": "60%"}),
          ("fx", "burst", 640, 230, {"at": "85%", "dur": 1.5, "text": "noisy", "color": "#E2362F", "size": 0.6}))
    s.nar("Back into the tiny hole they ran, as fast as they could!", ("walk", "tm", 120, TB_TOP, {"at": 0.1, "speed": 440, "pose": "run"}), ("walk", "cm", 120, TB_TOP, {"at": 0.2, "speed": 440, "pose": "run"}),
          ("hide", "tm", {"at": "45%"}), ("hide", "cm", {"at": "52%"}), ("pose", "dog", "happy", {"at": "60%"}), ("walk", "dog", 1500, 660, {"at": "70%", "speed": 300}), tail=0.5)

    # ---------------------------------------------------------------- 8 home sweet home
    s = t.scene("I want to go home", "ballroom_day", mood="calm", title="I want to go home")
    s.prop("tbl", "picnic", TB_X, TB_Y, 1.0, bread=3, plates=1)
    s.actor("tm", "mouse", 470, TB_TOP, TM_K, face=1, zy=900, **TM).actor("cm", "mouse", 590, TB_TOP, TM_K, face=-1, zy=900, **CM)
    s.say("cm", "Thank you, cousin. But I want to go home.", ("pose", "cm", "sad"), ("pose", "tm", "surprised"))
    s.say("cm", "I would rather eat seeds in peace, than cake with a cat!", ("pose", "cm", "talk"))
    s.say("tm", "I understand, cousin. Goodbye, and come again!", ("pose", "tm", "wave"), ("pose", "cm", "happy"), ("fx", "hearts", 530, 400, {"at": "40%", "dur": 2.6}), tail=0.5)

    # ---------------------------------------------------------------- 9 back in the meadow
    s = t.scene("Back in the meadow", "meadow_dusk", mood="calm", title="Back in the meadow")
    s.prop("tree", "bigtree", 330, 610, 1.0).prop("bsk", "basket", 640, 676, 0.8)
    s.actor("cm", "mouse", 1500, TM_Y, TM_K, face=-1, **CM)
    s.nar("So the country mouse went back to her little home under the big tree.", ("walk", "cm", 560, TM_Y, {"fit": True}), ("pose", "cm", "happy", {"at": -0.5}))
    s.nar("She ate her seeds and her corn, and she listened to the birds. It was quiet, and she was safe.", ("pose", "cm", "eat"), ("sfx", "munch", {"at": "30%"}),
          ("fx", "notes", 640, 420, {"at": "50%", "dur": 3.0}), ("pose", "cm", "happy", {"at": "70%"}))
    s.say("cm", "Home sweet home! There is no place like home!", ("pose", "cm", "cheer"), ("hop", "cm", {"at": "40%"}), ("fx", "hearts", "cm", 0, {"at": "30%", "dur": 3.0}),
          ("fx", "sparkle", 560, 420, {"at": "30%", "dur": 3.0, "r": 200}), tail=0.6)

    _outro(t, "Remember, little ones: a safe and happy home is better than all the cake in the world.", caption="There is no place like home!")
    return t


TALES = {"three-little-pigs": three_little_pigs, "tortoise-and-hare": tortoise_and_hare, "goldilocks": goldilocks,
         "red-riding-hood": red_riding_hood, "gingerbread-man": gingerbread_man, "three-billy-goats": three_billy_goats,
         "enormous-turnip": enormous_turnip, "stone-soup": stone_soup, "magic-porridge-pot": magic_porridge_pot, "cinderella": cinderella, "snow-white": snow_white, "elves-and-shoemaker": elves_shoemaker, "princess-and-pea": princess_pea, "little-red-hen": little_red_hen, "lion-and-mouse": lion_and_mouse, "boy-who-cried-wolf": boy_who_cried_wolf, "wolf-seven-goats": wolf_seven_goats, "town-country-mouse": town_country_mouse}


# ================================================================================================ voice casting
# Every character is a TYPE (a girl, a boy, a granny, a wolf, a giant...).  The type decides which REAL text-to-speech voice speaks, how fast, and how
# high or low its own melody is moved.  Nothing is bent by signal processing any more (no wobble, no growl, no chipmunk resampling): a wolf is a
# deep man's voice, a granny an old Irish lady, a mouse a high child voice; that is what makes the characters sound like people.
# The pitch setting is native: "+X Hz" multiplies the whole melody of the voice by 1 + X / 150 (+45Hz = 30 % higher, -30Hz = 20 % lower).
# Measured natural pitch (median, Hz) of the voices at +0Hz:  Ana 290, Maisie 283 (children) - Jenny 179, Aria 210, Sonia 200, Libby 195, Emily 216,
# Natasha 213, Molly 192, Clara 195, Ava 180 (women) - Christopher 125, Eric 117, Luke 118, William 127, Steffan 140, Thomas 137, Andrew 141, Brian 149,
# Liam 142, Roger 158, Ryan 183, Mitchell 177 (men) - Emel 225, Ahmet 143 (Turkish, the only two).
# The pitch of a voice cannot go beyond about +75 Hz (the service stops there), so the highest Turkish voices (baby, mouse) are Emel at +75.
# Only a few characters get a light effect: a little room around the big or magic ones (room), a darker or softer sound (bass, lp).
# A tale only says which type each of its characters is (CASTING); ("pig", 12) is the same type, but 12 Hz higher, to tell two of one type apart.
_EMEL, _AHMET = "tr-TR-EmelNeural", "tr-TR-AhmetNeural"
_JENNY, _ANA, _MAISIE, _ARIA, _SONIA, _LIBBY, _EMILY, _NATASHA, _MOLLY, _CLARA = ("en-US-JennyNeural", "en-US-AnaNeural", "en-GB-MaisieNeural",
    "en-US-AriaNeural", "en-GB-SoniaNeural", "en-GB-LibbyNeural", "en-IE-EmilyNeural", "en-AU-NatashaNeural", "en-NZ-MollyNeural", "en-CA-ClaraNeural")
_CHRIS, _ERIC, _LUKE, _WILLIAM, _STEFFAN, _THOMAS, _BRIAN, _LIAM, _ROGER, _RYAN, _MITCHELL, _ANDREW, _ANDREW_M, _AVA_M = ("en-US-ChristopherNeural",
    "en-US-EricNeural", "en-ZA-LukeNeural", "en-AU-WilliamMultilingualNeural", "en-US-SteffanNeural", "en-GB-ThomasNeural", "en-US-BrianMultilingualNeural",
    "en-CA-LiamNeural", "en-US-RogerNeural", "en-GB-RyanNeural", "en-NZ-MitchellNeural", "en-US-AndrewNeural", "en-US-AndrewMultilingualNeural",
    "en-US-AvaMultilingualNeural")
TYPES = {      # type: ((English voice, rate, pitch, effect), (Turkish voice, rate, pitch, effect))
    "nar": ((_JENNY, "-6%", "+0Hz", ""), (_EMEL, "-6%", "+0Hz", "")),
    # people
    "girl": ((_ANA, "-2%", "+10Hz", ""), (_EMEL, "-2%", "+55Hz", "")),
    "teen": ((_LIBBY, "-2%", "+22Hz", ""), (_EMEL, "-2%", "+15Hz", "")),
    "boy": ((_MAISIE, "+4%", "-35Hz", ""), (_EMEL, "+4%", "+36Hz", "")),
    "baby": ((_MAISIE, "+0%", "+20Hz", ""), (_EMEL, "+0%", "+75Hz", "")),
    "woman": ((_AVA_M, "-4%", "+12Hz", ""), (_EMEL, "-8%", "-18Hz", "")),
    "granny": ((_EMILY, "-14%", "-18Hz", ""), (_EMEL, "-14%", "-28Hz", "lp@7000")),
    "fakegranny": ((_ANDREW, "-8%", "+45Hz", ""), (_AHMET, "-8%", "+60Hz", "")),
    "man": ((_BRIAN, "-6%", "+0Hz", ""), (_AHMET, "-6%", "-8Hz", "")),
    "grandpa": ((_ANDREW_M, "-14%", "-12Hz", ""), (_AHMET, "-12%", "-14Hz", "lp@7000")),
    "prince": ((_THOMAS, "+0%", "+10Hz", ""), (_AHMET, "-2%", "+8Hz", "")),
    "king": ((_CHRIS, "-14%", "-25Hz", "room@0.07,0.5"), (_AHMET, "-14%", "-28Hz", "room@0.07,0.5")),
    "lord": ((_ERIC, "-8%", "-6Hz", ""), (_AHMET, "-10%", "-20Hz", "")),
    "queen": ((_SONIA, "-10%", "-15Hz", "room@0.06,0.5"), (_EMEL, "-12%", "-22Hz", "room@0.06,0.5")),
    "stepmother": ((_AVA_M, "-12%", "-20Hz", ""), (_EMEL, "-10%", "-20Hz", "")),
    "stepsister": ((_CLARA, "+6%", "+20Hz", ""), (_EMEL, "+6%", "+30Hz", "")),
    "witch": ((_EMILY, "-14%", "-30Hz", ""), (_EMEL, "-14%", "-40Hz", "lp@7000")),
    # magic folk
    "fairy": ((_MOLLY, "-8%", "+30Hz", "room@0.12,0.8"), (_EMEL, "-14%", "+0Hz", "room@0.14,0.9")),
    "mirror": ((_WILLIAM, "-18%", "-8Hz", "room@0.16,0.9"), (_AHMET, "-16%", "-10Hz", "room@0.16,0.9")),
    "dwarf": ((_ROGER, "+6%", "-8Hz", ""), (_AHMET, "+8%", "+22Hz", "")),
    "elf": ((_MITCHELL, "+10%", "+25Hz", ""), (_AHMET, "+10%", "+50Hz", "")),
    "elfgirl": ((_MAISIE, "+10%", "+18Hz", ""), (_EMEL, "+10%", "+55Hz", "")),
    "troll": ((_LUKE, "-16%", "-35Hz", "bass@2"), (_AHMET, "-16%", "-42Hz", "bass@2")),
    "giant": ((_CHRIS, "-16%", "-45Hz", "room@0.10,0.7"), (_AHMET, "-18%", "-58Hz", "room@0.10,0.7")),
    # animals
    "pig": ((_ROGER, "+2%", "+15Hz", ""), (_AHMET, "+4%", "+25Hz", "")),
    "wolf": ((_CHRIS, "-10%", "-28Hz", "bass@2"), (_AHMET, "-10%", "-36Hz", "bass@2")),
    "hare": ((_MITCHELL, "+8%", "+25Hz", ""), (_AHMET, "+8%", "+55Hz", "")),
    "tortoise": ((_STEFFAN, "-20%", "-10Hz", "lp@7000"), (_AHMET, "-20%", "-14Hz", "lp@7000")),
    "bear": ((_ERIC, "-12%", "-15Hz", ""), (_AHMET, "-12%", "-38Hz", "")),
    "mamabear": ((_SONIA, "-8%", "-22Hz", ""), (_EMEL, "-10%", "-26Hz", "")),
    "goat_little": ((_MAISIE, "+4%", "+5Hz", ""), (_EMEL, "+4%", "+60Hz", "")),
    "goat_mid": ((_LIAM, "+0%", "+10Hz", ""), (_AHMET, "+2%", "+30Hz", "")),
    "goat_big": ((_CHRIS, "-14%", "-20Hz", "bass@2"), (_AHMET, "-10%", "-36Hz", "bass@2")),
    "hen": ((_NATASHA, "+4%", "+15Hz", ""), (_EMEL, "+2%", "+40Hz", "")),
    "fox": ((_RYAN, "-4%", "-30Hz", ""), (_AHMET, "-4%", "+12Hz", "")),
    "tiny": ((_ANA, "+8%", "+40Hz", ""), (_EMEL, "+8%", "+75Hz", "")),                          # a mouse, a ladybird, a chick
    "lion": ((_CHRIS, "-12%", "-38Hz", "room@0.10,0.8"), (_AHMET, "-12%", "-44Hz", "room@0.10,0.8")),
}

CASTING = {    # tale: {character id of the tale: type, or (type, pitch offset in Hz)}
    "three-little-pigs": {"mama": "woman", "pig1": ("pig", 12), "pig2": ("pig", 0), "pig3": ("pig", -12), "wolf": "wolf"},
    "tortoise-and-hare": {"hare": "hare", "tort": "tortoise", "bear": "bear", "pig1": ("pig", 12), "pig2": ("pig", 0), "pig3": ("pig", -12)},
    "goldilocks": {"gold": "girl", "papa": "bear", "mama": "mamabear", "baby": "baby"},
    "red-riding-hood": {"red": "girl", "mama": "woman", "granny": "granny", "wolf": "wolf", "wolfg": "fakegranny", "wood": "man"},
    "gingerbread-man": {"gm": ("boy", 9), "woman": "granny", "man": "grandpa", "pig": "pig", "bear": "bear", "fox": "fox"},
    "three-billy-goats": {"lit": "goat_little", "mid": "goat_mid", "big": "goat_big", "troll": "troll"},
    "enormous-turnip": {"gpa": "grandpa", "gma": "granny", "kid": "girl", "pig": "pig", "hare": "hare", "bear": "bear", "pip": "tiny"},
    "stone-soup": {"fox": "fox", "hare": "hare", "pig": "pig", "goat": "goat_mid", "gma": "granny", "kid": "girl"},
    "magic-porridge-pot": {"kid": "girl", "mama": "woman", "old": "granny", "gpa": "grandpa", "gma": ("granny", -8), "nei": ("girl", 9)},
    "cinderella": {"cin": "teen", "cing": "teen", "sm": "stepmother", "s1": ("stepsister", 8), "s2": "stepsister", "fg": "fairy", "pr": "prince"},
    "snow-white": {"snow": "teen", "queen": "queen", "mir": "mirror", "dw": "dwarf", "old": "witch", "pr": "prince"},
    "elves-and-shoemaker": {"shoe": "man", "wife": "woman", "lady": "teen", "lord": "lord", "e1": "elf", "e2": "elfgirl"},
    "princess-and-pea": {"prince": "prince", "king": "king", "queen": "woman", "prn": "teen"},
    "little-red-hen": {"hen": "hen", "pig": "pig", "goat": "goat_mid", "hare": "hare"},
    "lion-and-mouse": {"lion": "lion", "mouse": "tiny", "fox": "fox", "hare": "hare", "bear": "bear"},
    "boy-who-cried-wolf": {"boy": "boy", "farmer": "grandpa", "granny": "granny", "mum": "woman"},
    "wolf-seven-goats": {"mama": "woman", "wolf": "wolf", "wolfs": "fakegranny", "k1": ("goat_little", 0), "k3": ("tiny", -12), "k5": ("goat_little", 12), "k7": "tiny"},
    "town-country-mouse": {"cm": "tiny", "tm": ("girl", 14), "cat": "fox", "dog": "bear"},
}


def cast_voices(key, lang="en"):
    """{character id: (voice, rate, pitch, effect)} of a tale, from its CASTING and the TYPES (the narrator included)."""
    i = 0 if lang == "en" else 1
    google = CT.enabled(lang)                                                          # the Google voices (cloudtts.py) speak first when BIBI_GOOGLE asks for them and the key is there
    kokoro = KT.enabled(lang)                                                          # the Kokoro voices (ktts.py) speak when BIBI_KOKORO asks for them and they are installed (and take over a line Google cannot make)
    out = {}
    for who, spec in dict(CASTING[key], nar="nar").items():
        typ, off = (spec, 0) if isinstance(spec, str) else spec
        v, r, p, fx = TYPES[typ][i]
        if off:
            p = "%+dHz" % (int(p[:-2]) + off)                                          # the same type, a little higher or lower
        g = CT.cast(typ, lang, (v, r, p, fx), off) if google else None                 # (the Edge voice above stands in for it whenever neither can make a line)
        k = KT.cast(typ, lang, (v, r, p, fx), off) if kokoro else None
        if g:
            if k:
                CT.link(g, k)
            v, r, p, fx = g
        elif k:
            v, r, p, fx = k
        VO.fx_parse(fx)                                                                # a typo in an effect name fails here, when the tale is built
        out[who] = (v, r, p, fx)
    return out


def build(key, lang="en"):
    """A fresh Tale of TALES[key] in `lang` ("en", or "tr" = the Turkish lines, voices, title and description of tales_tr.py)."""
    t = TALES[key](lang)
    if lang != "en":
        from . import tales_tr
        tales_tr.localize(t, key)
    if key in CASTING:                                                                   # the voices by character type (a character without a type keeps its old voice)
        t.voices = dict(t.voices, **cast_voices(key, lang))
    return t
