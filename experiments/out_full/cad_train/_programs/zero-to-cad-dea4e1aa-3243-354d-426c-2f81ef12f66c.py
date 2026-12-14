import sand3d as s3d

BAR_LENGTH = 80.0
BAR_WIDTH = 30.0
BAR_THICKNESS = 10.0
CLIP_HEIGHT = 25.0
ARC_EXTRA_HEIGHT = 5.0
POCKET_WIDTH = 12.0
POCKET_DEPTH = 6.0
POCKET_OFFSET_Y = -5.0
HOLE_DIAMETER = 5.0
HOLE_SPACING_X = 20.0
HOLE_SPACING_Y = 12.0
HOLE_GRID_ROWS = 2
HOLE_GRID_COLS = 2
CHAMFER_DISTANCE = 1.5

half_width = BAR_WIDTH / 2
half_height = CLIP_HEIGHT / 2
profile = s3d.poly([(-half_width, -half_height - 2.5), (half_width, -half_height - 2.5), (half_width, half_height * 0.2 - 2.5), s3d.arc(through=(0, half_height + ARC_EXTRA_HEIGHT - 2.5), to=(-half_width, half_height - 2.5))])
body = s3d.extrude("Profile", profile, BAR_THICKNESS)
s3d.pocket(body, s3d.rect(POCKET_WIDTH, POCKET_DEPTH), depth=POCKET_DEPTH, on=s3d.Frame((0, POCKET_OFFSET_Y - 2.5, BAR_THICKNESS)))
hole_plane = s3d.Frame((-HOLE_SPACING_X / 2, 0, BAR_THICKNESS / 2 - HOLE_SPACING_Y / 2), normal=(0, 1, 0), up=(0, 0, 1))
s3d.hole(body, HOLE_DIAMETER, on=s3d.grid(HOLE_GRID_COLS, HOLE_GRID_ROWS, HOLE_SPACING_X, HOLE_SPACING_Y, on=hole_plane))
s3d.chamfer(body, CHAMFER_DISTANCE, edges="side", angle=30)