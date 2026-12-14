import sand3d as s3d

COVER_WIDTH = 80.0
COVER_HEIGHT = 50.0
COVER_THICKNESS = 6.0
WALL_THICKNESS = 3.0
INNER_CORNER_RADIUS = 2.0
CHAMFER_SIZE = 0.8
POCKET_WIDTH = 20.0
POCKET_HEIGHT = 12.0
POCKET_DEPTH = 4.0
POCKET_CENTER_X = 0.0
POCKET_CENTER_Y = 0.0

inner_width = COVER_WIDTH - 2 * WALL_THICKNESS
inner_height = COVER_HEIGHT - 2 * WALL_THICKNESS
cover = s3d.extrude("cover", s3d.rect(COVER_WIDTH, COVER_HEIGHT, r=INNER_CORNER_RADIUS), COVER_THICKNESS)
opening = s3d.extrude("opening", s3d.rect(inner_width, inner_height, r=INNER_CORNER_RADIUS), COVER_THICKNESS)
s3d.cut(cover, opening)
s3d.chamfer(cover, CHAMFER_SIZE, edges="top")