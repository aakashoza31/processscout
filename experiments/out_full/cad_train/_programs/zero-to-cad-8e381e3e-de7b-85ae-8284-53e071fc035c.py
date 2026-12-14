import sand3d as s3d

BASE_WIDTH = 70.0
TOP_WIDTH = 40.0
DEPTH = 30.0
HEIGHT = 80.0
NUM_SECTIONS = 5
BOLT_HOLE_DIA = 5.0
BOLT_GRID_ROWS = 2
BOLT_GRID_COLS = 2
BOLT_GRID_MARGIN = 5.0
CHAMFER_DIST = 2.0

body = s3d.loft("LoftedBlock",
    s3d.at(s3d.rect(BASE_WIDTH, DEPTH), z=0),
    s3d.at(s3d.rect(62.5, DEPTH), z=HEIGHT / 4),
    s3d.at(s3d.rect(55.0, DEPTH), z=HEIGHT / 2),
    s3d.at(s3d.rect(47.5, DEPTH), z=3 * HEIGHT / 4),
    s3d.at(s3d.rect(TOP_WIDTH, DEPTH), z=HEIGHT))

bolt_frames = [
    s3d.Frame((0, -DEPTH / 2 + BOLT_GRID_MARGIN, BOLT_GRID_MARGIN), normal=(1, 0, 0)),
    s3d.Frame((0, DEPTH / 2 - BOLT_GRID_MARGIN, BOLT_GRID_MARGIN), normal=(1, 0, 0)),
    s3d.Frame((0, -DEPTH / 2 + BOLT_GRID_MARGIN, HEIGHT - BOLT_GRID_MARGIN), normal=(1, 0, 0)),
    s3d.Frame((0, DEPTH / 2 - BOLT_GRID_MARGIN, HEIGHT - BOLT_GRID_MARGIN), normal=(1, 0, 0)),
]
s3d.hole(body, BOLT_HOLE_DIA, on=bolt_frames)
s3d.chamfer(body, CHAMFER_DIST, edges="all")