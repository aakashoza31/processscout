import sand3d as s3d

PLATE_LENGTH = 80
PLATE_WIDTH = 60
PLATE_THICKNESS = 6
CORNER_CHAMFER = 2
POCKET_LENGTH = 40
POCKET_WIDTH = 30
POCKET_DEPTH = 4
RIB_HEIGHT = 3
RIB_WIDTH = 4
RIB_SPACING = 10
MOUNT_HOLE_DIAMETER = 4
MOUNT_HOLE_OFFSET = 10

plate = s3d.extrude("plate", s3d.poly([(-38, -30), (38, -30), (40, -28), (40, 28), (38, 30), (-38, 30), (-40, 28), (-40, -28)]), PLATE_THICKNESS)
s3d.pocket(plate, s3d.rect(POCKET_LENGTH, POCKET_WIDTH), depth=PLATE_THICKNESS + POCKET_DEPTH, on=plate.face("top"))
rib_y = s3d.at(s3d.box("rib_y", RIB_WIDTH, PLATE_WIDTH - 2 * RIB_SPACING, RIB_HEIGHT), z=PLATE_THICKNESS)
rib_x = s3d.at(s3d.box("rib_x", PLATE_LENGTH - 2 * RIB_SPACING, RIB_WIDTH, RIB_HEIGHT), z=PLATE_THICKNESS + RIB_HEIGHT)
s3d.join(plate, rib_y, rib_x)