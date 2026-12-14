import sand3d as s3d
LEG_LENGTH = 70.0
FRAME_THICKNESS = 12.0
HEIGHT = 15.0
KEY_LENGTH = 20.0
KEY_WIDTH = 6.0
KEY_DEPTH = 4.0
HOLE_DIAMETER = 5.0
HOLE_DEPTH = 8.0
HOLE_SPACING = 20.0
CHAMFER_DIST = 1.5
BEVEL_CUT_WIDTH = 10.0
BEVEL_CUT_DEPTH = 5.0

base = s3d.extrude("Cross frame", s3d.rect(LEG_LENGTH, FRAME_THICKNESS), HEIGHT)
vertical = s3d.extrude("Vertical leg", s3d.rect(FRAME_THICKNESS, LEG_LENGTH), HEIGHT)
s3d.join(base, vertical)
key_x = LEG_LENGTH / 2 - KEY_LENGTH / 2
key_y = FRAME_THICKNESS / 2
key = s3d.at(s3d.box("Key pocket tool", KEY_LENGTH, KEY_WIDTH, KEY_DEPTH + HEIGHT), x=key_x, y=key_y, z=-HEIGHT)
s3d.cut(base, key)
s3d.hole(base, HOLE_DIAMETER, depth=HOLE_DEPTH, on=[(0, HOLE_SPACING), (0, 2 * HOLE_SPACING), (0, 3 * HOLE_SPACING)])
s3d.chamfer(base, CHAMFER_DIST, edges="top")