import sand3d as s3d

PLATE_LENGTH = 100
PLATE_WIDTH = 60
PLATE_THICKNESS = 6
FLANGE_WIDTH = 10
FLANGE_THICKNESS = 3
RECESS_MARGIN = 20
RECESS_DEPTH = 4
HOLE_DIAMETER = 5
HOLE_SPACING = 12
NUM_HOLES = 6
CHAMFER_SIZE = 1

plate = s3d.box("plate", PLATE_LENGTH, PLATE_WIDTH, PLATE_THICKNESS)
rib_h = s3d.at(s3d.box("rib_h", PLATE_LENGTH, FLANGE_WIDTH, FLANGE_THICKNESS), y=PLATE_WIDTH / 2 - FLANGE_WIDTH / 2, z=PLATE_THICKNESS)
rib_h2 = s3d.transform(s3d.copy(rib_h), mirror="y")
rib_v = s3d.at(s3d.box("rib_v", FLANGE_WIDTH, PLATE_WIDTH - 2 * FLANGE_WIDTH, FLANGE_THICKNESS), x=PLATE_LENGTH / 2 - FLANGE_WIDTH / 2, z=PLATE_THICKNESS)
rib_v2 = s3d.transform(s3d.copy(rib_v), mirror="x")
s3d.join(plate, rib_h, rib_h2, rib_v, rib_v2)
pocket = s3d.at(s3d.extrude("recess_tool", s3d.rect(PLATE_LENGTH - 2 * RECESS_MARGIN, PLATE_WIDTH - 2 * RECESS_MARGIN), RECESS_DEPTH), z=PLATE_THICKNESS + FLANGE_THICKNESS - RECESS_DEPTH)
s3d.cut(plate, pocket)
s3d.hole(plate, HOLE_DIAMETER, on=s3d.grid(NUM_HOLES, 1, HOLE_SPACING), depth=PLATE_THICKNESS + FLANGE_THICKNESS + CHAMFER_SIZE)
s3d.chamfer(plate, CHAMFER_SIZE, edges="side")