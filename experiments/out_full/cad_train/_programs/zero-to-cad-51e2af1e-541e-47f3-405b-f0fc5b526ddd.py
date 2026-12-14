import sand3d as s3d

PLATE_WIDTH = 80.0
PLATE_HEIGHT = 60.0
OUTER_THICKNESS = 6.0
WALL_THICKNESS = 2.0
GAP = OUTER_THICKNESS - 2 * WALL_THICKNESS
RIB_WIDTH = 2.0
RIB_COUNT_X = 4
RIB_COUNT_Y = 3
HOLE_RADIUS = 2.0
HOLE_SPACING = 15.0
CHAMFER_DIST = 0.5
INTERIOR_WIDTH = PLATE_WIDTH - 2 * WALL_THICKNESS
INTERIOR_HEIGHT = PLATE_HEIGHT - 2 * WALL_THICKNESS
HOLES_X = int(PLATE_WIDTH / HOLE_SPACING)
HOLES_Y = int(PLATE_HEIGHT / HOLE_SPACING)

plate = s3d.box("Plate", PLATE_WIDTH, PLATE_HEIGHT, OUTER_THICKNESS)
cavity = s3d.at(s3d.box("Cavity", INTERIOR_WIDTH, INTERIOR_HEIGHT, GAP), z=WALL_THICKNESS)
s3d.cut(plate, cavity)
horizontal = s3d.at(s3d.box("Horizontal rib", INTERIOR_WIDTH, RIB_WIDTH, GAP), z=WALL_THICKNESS)
horizontal = s3d.at(horizontal, on=s3d.grid(1, RIB_COUNT_Y, py=INTERIOR_HEIGHT / (RIB_COUNT_Y + 1)))
vertical = s3d.at(s3d.box("Vertical rib", RIB_WIDTH, INTERIOR_HEIGHT, GAP), z=WALL_THICKNESS)
vertical = s3d.at(vertical, on=s3d.grid(RIB_COUNT_X, 1, px=INTERIOR_WIDTH / (RIB_COUNT_X + 1)))
s3d.join(plate, horizontal, vertical)
s3d.hole(plate, 2 * HOLE_RADIUS, on=s3d.grid(HOLES_X, HOLES_Y, HOLE_SPACING, HOLE_SPACING))
s3d.chamfer(plate, CHAMFER_DIST, edges="side")