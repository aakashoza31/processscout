import sand3d as s3d
MAX_DIM = 100.0
TOTAL_WIDTH = 80.0
TOTAL_HEIGHT = 60.0
BASE_THICKNESS = 5.0
RIDGE_WIDTH = 60.0
RIDGE_HEIGHT = 30.0
RIDGE_THICKNESS = 3.0
RIDGE_FILLET_RADIUS = 2.0
VENT_OVAL_WIDTH = 12.0
VENT_OVAL_HEIGHT = 8.0
VENT_FILLET_RADIUS = 4.0
VENT_SPACING_X = 18.0
VENT_SPACING_Y = 15.0
VENT_ROWS = 3
VENT_COLS = 4
CHAMFER_DIST = 1.0
MOUNT_HOLE_DIA = 6.0
MOUNT_HOLE_OFFSET_Y = 20.0
base = s3d.box("base", TOTAL_WIDTH, TOTAL_HEIGHT, BASE_THICKNESS)
s3d.chamfer(base, CHAMFER_DIST, edges="all")
ridge = s3d.at(s3d.box("ridge", RIDGE_WIDTH, RIDGE_HEIGHT, RIDGE_THICKNESS), z=BASE_THICKNESS)
s3d.fillet(ridge, RIDGE_FILLET_RADIUS, edges="all")
s3d.join(base, ridge)
s3d.hole(base, MOUNT_HOLE_DIA, on=(0, MOUNT_HOLE_OFFSET_Y))
vent = s3d.extrude("vent cutter", s3d.ellipse(VENT_OVAL_WIDTH, VENT_OVAL_HEIGHT), BASE_THICKNESS + RIDGE_THICKNESS + 0.02)
row_a = s3d.grid(4, 1, VENT_SPACING_X).move(x=-4, y=-22.5, z=-0.01)
row_b = s3d.grid(3, 1, VENT_SPACING_X).move(x=-4, y=-7.5, z=-0.01)
row_c = s3d.grid(4, 1, VENT_SPACING_X).move(x=-4, y=7.5, z=-0.01)
cutters = s3d.at(vent, on=row_a + row_b + row_c)
s3d.cut(base, cutters)
