import sand3d as s3d

PLATE_LENGTH = 100.0
PLATE_WIDTH = 60.0
PLATE_THICKNESS = 5.0
CORNER_RADIUS = 5.0
SLOT_WIDTH = 10.0
SLOT_LENGTH = 80.0
HOLE_DIAMETER = 8.0
HOLE_SPACING = 20.0
NUM_HOLES = 4
RIB_HEIGHT = 8.0
RIB_WIDTH = 5.0
CHAMFER_DISTANCE = 1.0

plate = s3d.extrude("plate", s3d.rect(PLATE_WIDTH, PLATE_LENGTH, r=CORNER_RADIUS), PLATE_THICKNESS)
slot_profile = s3d.at(s3d.extrude("slot", s3d.slot(SLOT_LENGTH, SLOT_WIDTH), PLATE_THICKNESS + RIB_HEIGHT + 2.0), rz=90, z=-1.0)
s3d.cut(plate, slot_profile)
s3d.chamfer(plate, CHAMFER_DISTANCE, edges="top bottom", angle=45)
ribs = s3d.at(s3d.extrude("rib", s3d.rect(RIB_WIDTH, PLATE_LENGTH), RIB_HEIGHT), on=s3d.grid(2, 1, PLATE_WIDTH - RIB_WIDTH), z=PLATE_THICKNESS)
s3d.join(plate, ribs)