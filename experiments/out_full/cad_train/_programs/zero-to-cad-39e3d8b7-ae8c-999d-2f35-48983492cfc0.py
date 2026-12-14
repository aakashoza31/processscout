import sand3d as s3d

PLATE_LENGTH = 80.0
PLATE_WIDTH = 60.0
PLATE_THICKNESS = 5.0
CUTOUT_LENGTH = 50.0
CUTOUT_WIDTH = 30.0
CUTOUT_DEPTH = 4.0
HOLE_DIAMETER = 5.0
HOLE_SPACING = 40.0
CHAMFER_SIZE = 0.6
RIB_HEIGHT = 2.0
RIB_WIDTH = 4.0
RIB_SPACING = 10.0
RIB_OFFSET = 5.0
FILLET_RADIUS = 0.3

plate = s3d.box("Base", PLATE_LENGTH, PLATE_WIDTH, PLATE_THICKNESS)
s3d.pocket(plate, s3d.rect(CUTOUT_LENGTH, CUTOUT_WIDTH), depth=CUTOUT_DEPTH, on=plate.face("top"))
s3d.hole(plate, HOLE_DIAMETER, on=s3d.grid(2, 1, HOLE_SPACING))
rib_count = int((PLATE_LENGTH - 2 * RIB_OFFSET) // RIB_SPACING) + 1
rib_overlap = PLATE_THICKNESS / 1000
ribs = s3d.at(s3d.box("Rib", RIB_WIDTH, PLATE_WIDTH - 2 * RIB_OFFSET, RIB_HEIGHT + rib_overlap), on=s3d.grid(rib_count, 1, RIB_SPACING), z=PLATE_THICKNESS - rib_overlap)
s3d.join(plate, ribs)
s3d.fillet(plate, FILLET_RADIUS, edges="all")