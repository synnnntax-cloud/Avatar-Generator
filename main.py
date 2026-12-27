import random
import avatar

eye_size = random.choice(("small", "medium", "large"))
nose_shape = random.choice(("triangle", "button"))
mouth_expression = random.choice(("smile", "neutral", "teeth"))
bow_position = random.choice(("hair", "bowtie"))

if bow_position == "hair":
    avatar.draw_bow("hair")

avatar.draw_eyes(eye_size)
avatar.draw_nose(nose_shape)
avatar.draw_mouth(mouth_expression)

if bow_position == "bowtie":
    avatar.draw_bow("bowtie")