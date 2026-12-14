import sand3d as s3d

BLOCK_WIDTH = 80
BLOCK_HEIGHT = 50
BLOCK_LENGTH = 60
WALL_THICKNESS = 5
NOTCH_WIDTH = 30
NOTCH_HEIGHT = 10
GROOVE_RADIUS = 8
KEY_WIDTH = 12
KEY_DEPTH = 6
KEY_LENGTH = BLOCK_LENGTH * 0.8
CHAMFER_DIST = 1.5
HOLE_DIA = 8
HOLE_MARGIN = 12

body = s3d.box("Body", BLOCK_WIDTH, BLOCK_HEIGHT, BLOCK_LENGTH)
s3d.cut(body, s3d.at(s3d.box("Interior", BLOCK_WIDTH - 2 * WALL_THICKNESS, BLOCK_HEIGHT - 2 * WALL_THICKNESS, BLOCK_LENGTH - 2 * WALL_THICKNESS), z=WALL_THICKNESS))
s3d.cut(body, s3d.box("Notch", NOTCH_WIDTH, NOTCH_HEIGHT, BLOCK_LENGTH + 2 * WALL_THICKNESS))
s3d.cut(body, s3d.cylinder("Groove", 2 * GROOVE_RADIUS, BLOCK_LENGTH + 2 * WALL_THICKNESS))
key_cutter_depth = KEY_DEPTH + 2 * WALL_THICKNESS
keyway = s3d.box("Keyway", KEY_WIDTH, key_cutter_depth, KEY_LENGTH)
keyway = s3d.at(keyway, y=BLOCK_HEIGHT / 2 - key_cutter_depth / 2, z=0)
s3d.cut(body, keyway)
s3d.hole(body, HOLE_DIA, on=s3d.grid(2, 2, 2 * HOLE_MARGIN, 2 * HOLE_MARGIN))
s3d.chamfer(body, CHAMFER_DIST, edges="top")