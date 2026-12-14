import sand3d as s3d

LENGTH = 40.0
WIDTH = 21.0
HEIGHT = 7.0
SLOT_LENGTH = 30.0
SLOT_WIDTH = 3.0
SLOT_DEPTH = 4.0

body = s3d.box("Body", LENGTH, WIDTH, HEIGHT)
body = s3d.at(body, x=-LENGTH / 2, y=-WIDTH / 2)
slot = s3d.box("slot tool", SLOT_LENGTH, SLOT_WIDTH, SLOT_DEPTH)
slot = s3d.at(slot, x=-LENGTH / 2, y=-10.7, z=HEIGHT - SLOT_DEPTH)
notch_length = 0.247
notch_width = 12.2 - 9.26
notch = s3d.box("notch tool", notch_length, notch_width, SLOT_DEPTH)
notch = s3d.at(notch, x=-LENGTH + notch_length / 2, y=-(12.2 + 9.26) / 2, z=HEIGHT - SLOT_DEPTH)
s3d.cut(body, slot, notch)
s3d.at(body, x=0, y=0)