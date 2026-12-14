import sand3d as s3d

LEVER_LENGTH = 80.0
LEVER_WIDTH = 30.0
LEVER_THICKNESS = 10.0
SLOT_WIDTH = 6.0
SLOT_LENGTH = 40.0
FILLET_RADIUS = 2.0
CHAMFER_DISTANCE = 0.5
MOUNT_HOLE_DIAMETER = 5.0
MOUNT_HOLE_OFFSET = 30.0
RIB_WIDTH = 8.0
RIB_HEIGHT = 4.0
RIB_THICKNESS = 2.0
RIB_SPACING = 20.0

plate = s3d.extrude("lever", s3d.rect(LEVER_LENGTH, LEVER_WIDTH, r=FILLET_RADIUS), LEVER_THICKNESS)
slot_tool = s3d.extrude("slot tool", s3d.rect(SLOT_WIDTH, SLOT_LENGTH), LEVER_THICKNESS)
s3d.cut(plate, slot_tool)
s3d.hole(plate, MOUNT_HOLE_DIAMETER, on=s3d.grid(2, 1, LEVER_LENGTH - 2 * MOUNT_HOLE_OFFSET))
ribs = s3d.at(s3d.box("rib", RIB_WIDTH, RIB_HEIGHT, RIB_THICKNESS), on=s3d.grid(3, 1, RIB_SPACING), z=LEVER_THICKNESS)
s3d.join(plate, ribs)
pockets = s3d.at(s3d.extrude("underside pocket", s3d.rect(RIB_WIDTH - 2, RIB_HEIGHT - 2), RIB_THICKNESS / 2), on=s3d.grid(3, 1, RIB_SPACING))
s3d.cut(plate, pockets)