import sand3d as s3d

BASE_LENGTH = 80.0
BASE_WIDTH = 60.0
BASE_THICKNESS = 5.0
PLATFORM_LENGTH = 70.0
PLATFORM_WIDTH = 50.0
PLATFORM_OUTER_HEIGHT = 12.0
PLATFORM_STEP_HEIGHT = 8.0
INNER_FRAME_MARGIN = 5.0
CHAMFER_SIZE = 1.0
HOLE_DIAMETER = 4.0
HOLE_GRID_ROWS = 2
HOLE_GRID_COLS = 4
HOLE_SPACING_X = 20.0
HOLE_SPACING_Y = 30.0

base = s3d.extrude("base", s3d.rect(BASE_LENGTH, BASE_WIDTH), BASE_THICKNESS)
s3d.chamfer(base, CHAMFER_SIZE, edges="top")
platform = s3d.extrude("platform", s3d.rect(PLATFORM_LENGTH, PLATFORM_WIDTH), PLATFORM_OUTER_HEIGHT)
s3d.chamfer(platform, CHAMFER_SIZE, edges="top")
platform = s3d.at(platform, z=BASE_THICKNESS)
part = s3d.join(base, platform)
inner_cutter = s3d.at(s3d.extrude("inner cutter", s3d.rect(PLATFORM_LENGTH - 2 * INNER_FRAME_MARGIN, PLATFORM_WIDTH - 2 * INNER_FRAME_MARGIN), PLATFORM_STEP_HEIGHT), z=BASE_THICKNESS)
s3d.cut(part, inner_cutter)
s3d.hole(part, HOLE_DIAMETER, on=s3d.grid(HOLE_GRID_COLS, HOLE_GRID_ROWS, HOLE_SPACING_X, HOLE_SPACING_Y))