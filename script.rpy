define r = Character("Rapstol")
image bg ship = "ship-deck.png"
image rabstol = "smiling-rapstol.png"

label start:
    scene bg ship with fade 

    "The screen flickers as the 2GB RAM struggles to breathe..."

    # التصحيح هنا: النقطتين بعد اسم الصورة، والأرقام بدون نقطتين قبلها
    show rabstol:
        zoom 0.2      # جرب 0.2 أو 0.1 إذا كان لا يزال عملاقاً
        xalign 0.5    # في المنتصف أفقياً
        yalign 1.0    # 1.0 تعني أن أسفل الصورة يلمس أسفل الشاشة (هذا سيظهر وجهه)
    with dissolve

    r "Finally! I am alive in this ancient machine."

    menu:
        "Is it really you, Rabstol?":
            jump identity_check
        "How is the weather in the CPU?":
            jump weather_check

label identity_check:
    r "I am the digital ghost of Rabstol, created with pure Python power!"
    jump ending

label weather_check:
    r "It's hot in here! Someone should upgrade this fan from 2007."
    jump ending

label ending:
    "End of the first absurd adventure."
    r "See you in the next 'Habda'!"
    
    return