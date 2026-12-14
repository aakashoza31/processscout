import sand3d as s3d

OUTER_DIAMETER = 60.0
WALL_THICKNESS = 5.0
HEIGHT = 40.0
EDGE_CHAMFER = 0.5
KEYWAY_GROOVE = 2.0
KEYWAY_LENGTH = 10.0
VENT_COUNT = 5
VENT_WIDTH = 8.0
VENT_HEIGHT = 6.0
VENT_MARGIN = 5.0

OUTER_RADIUS = OUTER_DIAMETER / 2
INNER_RADIUS = OUTER_RADIUS - WALL_THICKNESS
VENT_SPACING = (HEIGHT - 2 * VENT_MARGIN) / (VENT_COUNT - 1)
VENT_CUTTER_DEPTH = WALL_THICKNESS + 0.2

sleeve = s3d.tube("XMountSocket", OUTER_DIAMETER, INNER_RADIUS * 2, HEIGHT)
s3d.chamfer(sleeve, EDGE_CHAMFER, edges="top bottom")
keyway_x = OUTER_RADIUS - KEYWAY_GROOVE / 2
keyway = s3d.at(s3d.box("keyway", KEYWAY_GROOVE, KEYWAY_LENGTH, HEIGHT), x=keyway_x)
keyway_mirror = s3d.transform(s3d.copy(keyway), mirror="x")
s3d.cut(sleeve, keyway, keyway_mirror)
vent = s3d.at(s3d.box("vent", VENT_WIDTH, VENT_CUTTER_DEPTH, VENT_HEIGHT), x=OUTER_RADIUS - WALL_THICKNESS / 2, z=VENT_MARGIN)
vents = s3d.at(vent, on=s3d.grid(1, VENT_COUNT, 0, VENT_SPACING).move(z=VENT_HEIGHT / 2))
s3d.cut(sleeve, vents)