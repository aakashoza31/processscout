import sand3d as s3d

OUTER_WIDTH = 150.0
OUTER_HEIGHT = 100.0
PLATE_DEPTH = 19.05
OPENING_WIDTH = 124.6
OPENING_HEIGHT = 61.9
LUG_WIDTH = 25.4
LUG_PROJECTION = 25.4
LUG_SPACING = 12.7
LUG_HOLE_RADIUS = 3.81
LUG_HOLE_Z = 20.32
TOP_CHANNEL_Y = 41.25
CHANNEL_HEIGHT = 2.54
CHANNEL_DEPTH = 2.54
SIDE_CHANNEL_X = 68.0
RAIL_HOLE_RADIUS = 3.175

frame = s3d.box("Frame", OUTER_WIDTH, OUTER_HEIGHT, PLATE_DEPTH)
s3d.cut(frame, s3d.at(s3d.box("Opening", OPENING_WIDTH, OPENING_HEIGHT, PLATE_DEPTH + 2), z=-1))
for y in (TOP_CHANNEL_Y, -TOP_CHANNEL_Y):
    s3d.cut(frame, s3d.at(s3d.box("Rail channel", 133.35, CHANNEL_HEIGHT, CHANNEL_DEPTH + 0.02), y=y, z=PLATE_DEPTH - CHANNEL_DEPTH))
for x in (-SIDE_CHANNEL_X, SIDE_CHANNEL_X):
    s3d.cut(frame, s3d.at(s3d.box("Side channel", 2.54, 70.0, CHANNEL_DEPTH + 0.02), x=x, z=PLATE_DEPTH - CHANNEL_DEPTH))
for x, y in ((-68.65, 6.44), (68.637, 7.95)):
    s3d.hole(frame, RAIL_HOLE_RADIUS * 2, on=(x, y))

for x in (-LUG_SPACING / 2, LUG_SPACING / 2):
    lug = s3d.at(s3d.box("Tab base", LUG_WIDTH, LUG_PROJECTION, 12.7), x=x, y=-62.7)
    crown = s3d.at(s3d.cylinder("Tab crown", LUG_WIDTH, LUG_PROJECTION), x=x, y=-50.0, z=12.7, rx=90)
    s3d.join(frame, lug, crown)
    tab_hole = s3d.at(s3d.cylinder("Tab hole tool", LUG_HOLE_RADIUS * 2, LUG_PROJECTION + 2), x=x, y=-50.0, z=LUG_HOLE_Z, rx=90)
    s3d.cut(frame, tab_hole)