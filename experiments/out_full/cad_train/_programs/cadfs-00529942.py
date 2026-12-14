import sand3d as s3d

WIDTH = 37.94
HEIGHT = 32.16
DEPTH = 25.4
SLOT_LOW = 25.46
SLOT_HIGH = 32.45
SLOT_LEFT = 6.58
SLOT_RIGHT = 18.83

# Rounded-to-0.01 mm vertices of the recovered sketch outline, centred on its XY bounds.
outline = [
    (-18.72, -15.67),
    (-6.02, -15.67),
    (-6.02, -9.32),
    (6.68, -9.32),
    (6.18, -15.65),
    (18.87, -16.08),
    (19.05, 15.67),
    (-19.05, 16.08),
]
body = s3d.extrude("ParametricSolid", s3d.poly(outline), DEPTH)
channel = s3d.box("UpperChannel", WIDTH + DEPTH, SLOT_HIGH - SLOT_LOW, SLOT_RIGHT - SLOT_LEFT)
channel = s3d.at(channel, x=0, y=(SLOT_LOW + SLOT_HIGH)/2 - HEIGHT/2, z=SLOT_LEFT)
s3d.cut(body, channel)