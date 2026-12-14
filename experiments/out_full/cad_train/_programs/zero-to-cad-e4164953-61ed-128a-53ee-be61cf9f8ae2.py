import sand3d as s3d

PLATE_LENGTH = 80.0
PLATE_WIDTH = 50.0
PLATE_THICKNESS = 8.0
RIB_HEIGHT = 5.0
RIB_WIDTH = 8.0
RIB_OFFSET = 5.0
SLOT_LENGTH = 40.0
SLOT_WIDTH = 12.0
SLOT_DEPTH = PLATE_THICKNESS - 1.0
CHAMFER_SIZE = 0.8
HOLE_DIAMETER = 5.0
HOLE_OFFSET = 20.0
POCKET_WIDTH = 30.0
POCKET_HEIGHT = 20.0
POCKET_DEPTH = 2.0
REINFORCE_OFFSET = 5.0
REINFORCE_WIDTH = 8.0

RIB_Y = PLATE_WIDTH / 2 - RIB_OFFSET - RIB_WIDTH / 2
REINFORCE_Y = -PLATE_WIDTH / 2 + REINFORCE_OFFSET + REINFORCE_WIDTH / 2
CUTTER_EXTENSION = CHAMFER_SIZE + 1.0

plate = s3d.extrude("plate", s3d.rect(PLATE_LENGTH, PLATE_WIDTH), PLATE_THICKNESS)
primary_rib = s3d.extrude("primary rib", s3d.rect(PLATE_LENGTH, RIB_WIDTH), RIB_HEIGHT)
s3d.chamfer(primary_rib, CHAMFER_SIZE)
primary_rib = s3d.at(primary_rib, y=RIB_Y, z=PLATE_THICKNESS)
reinforcing_rib = s3d.extrude("reinforcing rib", s3d.rect(PLATE_LENGTH, REINFORCE_WIDTH), RIB_HEIGHT)
s3d.chamfer(reinforcing_rib, CHAMFER_SIZE)
reinforcing_rib = s3d.at(reinforcing_rib, y=REINFORCE_Y, z=PLATE_THICKNESS)
s3d.join(plate, primary_rib, reinforcing_rib)
s3d.hole(plate, HOLE_DIAMETER, on=s3d.grid(2, 1, 2 * HOLE_OFFSET))
s3d.pocket(plate, s3d.rect(SLOT_LENGTH, SLOT_WIDTH), depth=SLOT_DEPTH, on=plate.face("top"))
s3d.pocket(plate, s3d.rect(POCKET_WIDTH, POCKET_HEIGHT), depth=POCKET_DEPTH + CUTTER_EXTENSION, on=plate.face("bottom"))