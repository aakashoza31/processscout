import sand3d as s3d

PLATE_LENGTH = 80.0
PLATE_WIDTH = 60.0
PLATE_THICKNESS = 5.0
CORNER_RADIUS = 5.0
POCKET_WIDTH = 30.0
POCKET_LENGTH = 40.0
POCKET_DEPTH = 2.0
SLOT_WIDTH = 5.0
SLOT_LENGTH = 20.0
SLOT_SPACING_X = 15.0
SLOT_SPACING_Y = 20.0
NUM_SLOTS_X = 4
NUM_SLOTS_Y = 2
SLOT_OFFSET_Y = 7.5
MARGIN = 10.0
RIB_HEIGHT = 1.0
RIB_WIDTH = 10.0
RIB_LENGTH = 30.0
RIB_FILLET_RADIUS = 1.0

plate = s3d.extrude("plate", s3d.rect(PLATE_LENGTH, PLATE_WIDTH, r=CORNER_RADIUS), PLATE_THICKNESS)
s3d.pocket(plate, s3d.rect(POCKET_WIDTH, POCKET_LENGTH), depth=POCKET_DEPTH)
slots = [s3d.Frame((-30, -20, 0)), s3d.Frame((-15, -20, 0)), s3d.Frame((0, -20, 0)), s3d.Frame((15, -20, 0)), s3d.Frame((-30, 7.5, 0)), s3d.Frame((-15, 7.5, 0)), s3d.Frame((0, 7.5, 0)), s3d.Frame((15, 7.5, 0))]
s3d.cut(plate, s3d.at(s3d.box("slot cutter", SLOT_LENGTH, SLOT_WIDTH, PLATE_THICKNESS), on=slots))
rib = s3d.extrude("rib", s3d.rect(RIB_LENGTH, RIB_WIDTH, r=RIB_FILLET_RADIUS), RIB_HEIGHT)
rib = s3d.at(rib, x=-PLATE_LENGTH/4)
s3d.join(plate, rib)