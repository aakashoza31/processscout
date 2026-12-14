import sand3d as s3d
BAR_WIDTH = 38.1
BAR_HEIGHT = 50.8
BAR_LENGTH = 584.2
SLOT_LENGTH = 38.1
SLOT_DEPTH = 25.4
SLOT_HEIGHT = 6.35
SLOT_POSITIONS = (139.7, 406.4)

bar = s3d.box("Bar", BAR_WIDTH, BAR_LENGTH, BAR_HEIGHT)
for slot_start in SLOT_POSITIONS:
    cutter = s3d.at(s3d.box("Notch", SLOT_DEPTH, SLOT_LENGTH, SLOT_HEIGHT), x=-BAR_WIDTH / 2 + SLOT_DEPTH / 2, y=slot_start + SLOT_LENGTH / 2 - BAR_LENGTH / 2, z=BAR_HEIGHT - SLOT_HEIGHT)
    s3d.cut(bar, cutter)