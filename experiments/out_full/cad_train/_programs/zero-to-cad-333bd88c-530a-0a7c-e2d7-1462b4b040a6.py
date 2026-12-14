import sand3d as s3d

BLOCK_WIDTH = 60.0
BLOCK_LENGTH = 40.0
BLOCK_THICKNESS = 12.0
HOLE_DIAMETER = 10.0
POCKET_WIDTH = 30.0
POCKET_HEIGHT = 20.0
POCKET_DEPTH = 6.0
POCKET_NOTCH_RADIUS = 5.0
EDGE_CHAMFER = 1.0
TOP_FILLET = 2.0

body = s3d.box("Part", BLOCK_WIDTH, BLOCK_LENGTH, BLOCK_THICKNESS)
s3d.chamfer(body, EDGE_CHAMFER, edges="side")
s3d.fillet(body, TOP_FILLET, edges="top")
s3d.hole(body, HOLE_DIAMETER)

pocket = s3d.box("pocket tool", POCKET_WIDTH, POCKET_DEPTH + 0.01, POCKET_HEIGHT - 2 * POCKET_NOTCH_RADIUS)
pocket = s3d.at(pocket, x=0, y=BLOCK_LENGTH / 2 - POCKET_DEPTH / 2, z=BLOCK_THICKNESS - POCKET_HEIGHT / 2)
notch = s3d.cylinder("pocket notch", 2 * POCKET_NOTCH_RADIUS, POCKET_DEPTH + 0.01)
notch = s3d.at(notch, x=0, y=BLOCK_LENGTH / 2 - POCKET_DEPTH / 2, z=BLOCK_THICKNESS + POCKET_NOTCH_RADIUS)
notch = s3d.transform(notch, rx=90)
pocket = s3d.join(pocket, notch)
s3d.cut(body, pocket)