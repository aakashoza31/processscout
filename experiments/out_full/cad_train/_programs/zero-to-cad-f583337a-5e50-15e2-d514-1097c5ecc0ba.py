import sand3d as s3d

RAIL_LENGTH = 80.0
RAIL_HEIGHT = 12.0
RAIL_WIDTH = 10.0
RIB_THICKNESS = 2.0
RIB_HEIGHT = 3.0
SLOT_WIDTH = 6.0
SLOT_HEIGHT = 8.0
SLOT_DEPTH = 3.0
HOLE_DIAMETER = 4.0
HOLE_SPACING = 25.0
NUM_HOLES = 3
CHAMFER_DIST = 0.3

rail = s3d.extrude("rail_body", s3d.poly([(0, 0), (RAIL_WIDTH, 0), (RAIL_WIDTH, RAIL_HEIGHT - RIB_HEIGHT), (RAIL_WIDTH - RIB_THICKNESS, RAIL_HEIGHT - RIB_HEIGHT), (RAIL_WIDTH - RIB_THICKNESS, RAIL_HEIGHT), (0, RAIL_HEIGHT)]), RAIL_LENGTH, on=s3d.Frame(normal=(1, 0, 0), up=(0, 0, 1)))
rail = s3d.transform(rail, x=-RAIL_LENGTH / 2, y=-RAIL_WIDTH / 2)
s3d.pocket(rail, s3d.rect(SLOT_WIDTH, SLOT_HEIGHT), depth=SLOT_DEPTH + RAIL_WIDTH / 2, on=s3d.Frame((0, RAIL_WIDTH / 2, RAIL_HEIGHT / 2), normal=(0, 1, 0), up=(1, 0, 0)))
s3d.hole(rail, HOLE_DIAMETER, on=s3d.grid(NUM_HOLES, 1, HOLE_SPACING).move(z=RAIL_HEIGHT))
s3d.chamfer(rail, CHAMFER_DIST, angle=1.0)