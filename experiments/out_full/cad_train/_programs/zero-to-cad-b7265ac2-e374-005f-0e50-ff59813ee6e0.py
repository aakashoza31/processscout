import sand3d as s3d

BASE_LENGTH = 80.0
BASE_WIDTH = 60.0
BASE_THICKNESS = 6.0
CROSS_BAR_WIDTH = 10.0
CROSS_HEIGHT = 8.0
M4_HOLE_DIA = 4.0
CHAMFER_DIST = 0.5
HOLE_OFFSET = 15.0

base = s3d.extrude("base", s3d.rect(BASE_LENGTH, BASE_WIDTH, chamfer=CHAMFER_DIST), BASE_THICKNESS)
bar_x = s3d.at(s3d.box("cross_x", BASE_WIDTH, CROSS_BAR_WIDTH, CROSS_HEIGHT), z=BASE_THICKNESS)
bar_y = s3d.at(s3d.box("cross_y", CROSS_BAR_WIDTH, BASE_LENGTH, CROSS_HEIGHT), z=BASE_THICKNESS)
s3d.join(bar_x, bar_y)
s3d.chamfer(bar_x, CHAMFER_DIST, edges="top")
s3d.join(base, bar_x)
s3d.hole(base, M4_HOLE_DIA, depth=BASE_THICKNESS + CROSS_HEIGHT + 2 * CHAMFER_DIST, on=s3d.grid(2, 2, BASE_LENGTH - 2 * HOLE_OFFSET, BASE_WIDTH - 2 * HOLE_OFFSET))