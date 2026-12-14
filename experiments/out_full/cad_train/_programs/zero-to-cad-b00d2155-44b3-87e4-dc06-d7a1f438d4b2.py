import sand3d as s3d

PLATE_WIDTH = 80.0
PLATE_DEPTH = 60.0
PLATE_THICKNESS = 5.0
RIB_HEIGHT = 6.0
RIB_WIDTH = 8.0
RIB_SPACING = 20.0
NUM_RIBS = 3
CUTOUT_WIDTH = 30.0
CUTOUT_DEPTH = 20.0
HOLE_DIAMETER = 5.5
HOLE_SPACING = 15.0
CHAMFER_SIZE = 0.8
RIB_CHAMFER = 0.4
HOLE_COUNT = 5

plate = s3d.extrude("RibbedPlate", s3d.rect(PLATE_WIDTH, PLATE_DEPTH, chamfer=CHAMFER_SIZE), PLATE_THICKNESS)
s3d.pocket(plate, s3d.rect(CUTOUT_WIDTH, CUTOUT_DEPTH), depth=PLATE_THICKNESS)
s3d.hole(plate, HOLE_DIAMETER, on=s3d.grid(HOLE_COUNT, 1, HOLE_SPACING))
rib_profile = s3d.rect(RIB_WIDTH, PLATE_DEPTH, chamfer=RIB_CHAMFER)
ribs = s3d.at(s3d.extrude("rib", rib_profile, RIB_HEIGHT), on=s3d.grid(NUM_RIBS, 1, RIB_SPACING), z=PLATE_THICKNESS)
s3d.join(plate, ribs)
