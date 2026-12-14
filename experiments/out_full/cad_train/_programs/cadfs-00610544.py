import sand3d as s3d

WIDTH = 300
HEIGHT = 256
NOTCH_WIDTH = 50
NOTCH_HEIGHT = 18
SIDE_MARGIN = 18
TOP_BOTTOM_MARGIN = 238
OFFSET = 25
DEPTH = 18

profile = s3d.poly([
    (-WIDTH, SIDE_MARGIN),
    (-WIDTH, TOP_BOTTOM_MARGIN),
    (-(WIDTH - NOTCH_WIDTH), TOP_BOTTOM_MARGIN),
    (-(WIDTH - NOTCH_WIDTH), HEIGHT),
    (-NOTCH_WIDTH, HEIGHT),
    (-NOTCH_WIDTH, TOP_BOTTOM_MARGIN),
    (0, TOP_BOTTOM_MARGIN),
    (0, SIDE_MARGIN),
    (-NOTCH_WIDTH, SIDE_MARGIN),
    (-NOTCH_WIDTH, 0),
    (-(WIDTH - NOTCH_WIDTH), 0),
    (-(WIDTH - NOTCH_WIDTH), SIDE_MARGIN),
])
part = s3d.extrude("Extruded sketch", profile, DEPTH)
s3d.at(part, x=0, y=OFFSET, z=0, rx=90)
s3d.at(part, x=WIDTH / 2, y=None, z=0)