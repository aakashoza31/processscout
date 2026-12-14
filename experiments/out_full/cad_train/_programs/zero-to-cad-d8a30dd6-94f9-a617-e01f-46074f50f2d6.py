import sand3d as s3d

PLATE_LENGTH = 80.0
PLATE_WIDTH = 70.0
PLATE_THICKNESS = 8.0
OUTER_RADIUS = 5.0
GROOVE_WIDTH = 30.0
GROOVE_DEPTH = 4.0
HOLE_DIAMETER = 8.0
HOLE_SPACING = 40.0
CHAMFER_SIZE = 1.0
RIB_HEIGHT = 3.0
RIB_WIDTH = 8.0
RIB_OFFSET = 20.0

plate = s3d.extrude("plate", s3d.rect(PLATE_LENGTH, PLATE_WIDTH, r=OUTER_RADIUS), PLATE_THICKNESS)
s3d.pocket(plate, s3d.rect(GROOVE_WIDTH, PLATE_WIDTH - 2 * OUTER_RADIUS), depth=GROOVE_DEPTH)
ribs = s3d.at(s3d.extrude("rib", s3d.rect(PLATE_LENGTH - 2 * OUTER_RADIUS, RIB_WIDTH), RIB_HEIGHT), on=s3d.grid(1, 2, 0, 2 * RIB_OFFSET), z=-RIB_HEIGHT)
s3d.join(plate, ribs)
s3d.hole(plate, HOLE_DIAMETER, on=[(0, 0), (-HOLE_SPACING / 2, 0), (HOLE_SPACING / 2, 0)])
s3d.chamfer(plate, CHAMFER_SIZE, edges="side")