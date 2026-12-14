import sand3d as s3d

SHAFT_DIAMETER = 30.0
SHAFT_LENGTH = 80.0
KEY_WIDTH = 10.0
KEY_DEPTH = 6.0
FILLET_RADIUS = 0.5
HOLE_DIAMETER = 5.0
HOLE_OFFSET = 12.0
GROOVE_RADIUS = SHAFT_DIAMETER / 2 - 3.0
GROOVE_WIDTH = 4.0
GROOVE_POSITION = 40.0

shaft = s3d.cylinder("Shaft", SHAFT_DIAMETER, SHAFT_LENGTH)
key_center_y = SHAFT_DIAMETER / 2 - KEY_DEPTH
key_profile = s3d.poly([
    (-KEY_WIDTH / 2, 0),
    (KEY_WIDTH / 2, 0),
    s3d.arc(through=(KEY_WIDTH / 2, KEY_DEPTH / 2), to=(0, KEY_DEPTH)),
    (-KEY_WIDTH / 2, KEY_DEPTH),
    s3d.arc(through=(-KEY_WIDTH / 2 - KEY_DEPTH / 2, KEY_DEPTH / 2), to=(-KEY_WIDTH / 2, 0)),
])
key_tool = s3d.extrude("Keyway cutter", key_profile, SHAFT_LENGTH, on=s3d.Frame((0, key_center_y, 0), normal=(1, 0, 0), up=(0, 0, 1)))
s3d.cut(shaft, key_tool)
s3d.fillet(shaft, FILLET_RADIUS, edges="top")
s3d.hole(shaft, HOLE_DIAMETER, on=s3d.grid(2, 1, 2 * HOLE_OFFSET, 0))
groove_inner_radius = GROOVE_RADIUS - GROOVE_WIDTH
groove = s3d.at(s3d.tube("Groove cutter", 2 * GROOVE_RADIUS, 2 * groove_inner_radius, GROOVE_WIDTH), z=SHAFT_LENGTH / 2 - GROOVE_POSITION)
s3d.cut(shaft, groove)