import sand3d as s3d

PLATE_LENGTH = 80.0
PLATE_WIDTH = 50.0
PLATE_THICKNESS = 10.0
GROOVE_WIDTH = 6.0
GROOVE_DEPTH = PLATE_THICKNESS / 2.0
BLIND_HOLE_DIAMETER = 12.0
BLIND_HOLE_DEPTH = PLATE_THICKNESS - 2.0
MOUNTING_HOLE_DIAMETER = 4.0
MOUNTING_HOLE_OFFSET = 8.0
RIB_HEIGHT = 3.0
RIB_WIDTH = 10.0
CHAMFER_SIZE = 1.0

plate = s3d.box("Retainer", PLATE_LENGTH, PLATE_WIDTH, PLATE_THICKNESS)
s3d.pocket(plate, s3d.rect(GROOVE_WIDTH, PLATE_WIDTH + PLATE_THICKNESS), depth=GROOVE_DEPTH, on=plate.face("top"))
# Blind bore rises from the underside, leaving two millimetres at the top.
s3d.hole(plate, BLIND_HOLE_DIAMETER, depth=BLIND_HOLE_DEPTH, on=s3d.Frame((0, 0, 0), normal=(0, 0, -1)))
s3d.hole(plate, MOUNTING_HOLE_DIAMETER, on=s3d.grid(2, 2, PLATE_LENGTH - 2 * MOUNTING_HOLE_OFFSET, PLATE_WIDTH - 2 * MOUNTING_HOLE_OFFSET))
ribs = s3d.at(s3d.box("Rib", RIB_WIDTH, RIB_HEIGHT, PLATE_THICKNESS), on=[s3d.Frame((-PLATE_LENGTH / 2 + RIB_WIDTH / 2 + 5, 0, 0)), s3d.Frame((PLATE_LENGTH / 2 - RIB_WIDTH / 2 - 5, 0, 0))])
s3d.join(plate, ribs)
s3d.chamfer(plate, CHAMFER_SIZE, edges="top bottom")