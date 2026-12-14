import sand3d as s3d

PLATE_LENGTH = 80.0
PLATE_WIDTH = 60.0
PLATE_THICKNESS = 5.0
HOLE_DIAMETER = 5.0
HOLE_SPACING_X = 15.0
HOLE_SPACING_Y = 15.0
NUM_HOLES_X = 4
NUM_HOLES_Y = 3
SLOT_WIDTH = 4.0
SLOT_LENGTH = 30.0
SLOT_OFFSET_Y = 20.0
CHAMFER_DISTANCE = 1.0
MOUNT_HOLE_DIA = 4.0
MOUNT_HOLE_MARGIN = 5.0
RIB_HEIGHT = 2.0
RIB_THICKNESS = 3.0
RIB_OFFSET = 10.0

plate = s3d.extrude("plate", s3d.poly([(-39, -30), (39, -30), (40, -29), (40, 29), (39, 30), (-39, 30), (-40, 29), (-40, -29)]), PLATE_THICKNESS)
s3d.hole(plate, MOUNT_HOLE_DIA, on=s3d.grid(2, 2, 66, 46))
s3d.hole(plate, HOLE_DIAMETER, on=s3d.grid(NUM_HOLES_X, NUM_HOLES_Y, HOLE_SPACING_X, HOLE_SPACING_Y))
slot_profile = s3d.poly([(-14, -2), (14, -2), (15, -1), (15, 1), (14, 2), (-14, 2), (-15, 1), (-15, -1)])
s3d.pocket(plate, slot_profile, on=s3d.Frame((0, -SLOT_OFFSET_Y, PLATE_THICKNESS)))
s3d.pocket(plate, slot_profile, on=s3d.Frame((0, SLOT_OFFSET_Y, PLATE_THICKNESS)))
rib = s3d.at(s3d.box("rib", PLATE_LENGTH - 2 * RIB_OFFSET, RIB_THICKNESS, RIB_HEIGHT), z=PLATE_THICKNESS)
s3d.join(plate, rib)