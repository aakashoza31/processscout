import sand3d as s3d
WIDTH = 63.5
HEIGHT = 52.5
OPENING_LEFT = 11.0
OPENING_RIGHT = 51.5
OPENING_BOTTOM = 5.0
OPENING_TOP = 45.5
THICKNESS = 4.0
SLOT_WIDTH = 3.0
SLOT_DEPTH = 3.0
SLOT_X_POSITIONS = (12.0, 47.5)
OPENING_WIDTH = OPENING_RIGHT - OPENING_LEFT
OPENING_HEIGHT = OPENING_TOP - OPENING_BOTTOM
plate = s3d.extrude("Frame", s3d.rect(WIDTH, HEIGHT), THICKNESS)
opening = s3d.extrude("Opening cutter", s3d.rect(OPENING_WIDTH, OPENING_HEIGHT), THICKNESS + 2)
opening = s3d.at(opening, x=(OPENING_LEFT + OPENING_RIGHT) / 2 - WIDTH / 2, y=(OPENING_BOTTOM + OPENING_TOP) / 2 - HEIGHT / 2, z=-1)
s3d.cut(plate, opening)
for x in SLOT_X_POSITIONS:
    notch = s3d.box("Notch cutter", SLOT_WIDTH, OPENING_BOTTOM, SLOT_DEPTH)
    notch = s3d.at(notch, x=x-WIDTH/2, y=OPENING_BOTTOM/2-HEIGHT/2, z=THICKNESS-SLOT_DEPTH)
    s3d.cut(plate, notch)
