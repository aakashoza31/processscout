import sand3d as s3d

BASE_WIDTH = 80.0
BASE_HEIGHT = 50.0
BASE_THICKNESS = 5.0
SLOT_WIDTH = 30.0
SLOT_HEIGHT = 15.0
SLOT_OFFSET_Y = -5.0
FILLET_RADIUS = 2.0
BLIND_HOLE_DIAMETER = 6.0
BLIND_HOLE_DEPTH = 3.0
MOUNT_HOLE_DIAMETER = 4.0
MOUNT_HOLE_SPACING = 40.0
MOUNT_HOLE_OFFSET_Y = 10.0
RIB_THICKNESS = 2.0
RIB_SPACING = 10.0
RIB_HEIGHT = 12.0
RIB_DEPTH = 2.0
EDGE_CHAMFER = 0.8

plate = s3d.extrude("base", s3d.rect(BASE_WIDTH, BASE_HEIGHT, chamfer=EDGE_CHAMFER), BASE_THICKNESS)
slot_tool = s3d.extrude("slot_tool", s3d.rect(SLOT_WIDTH, SLOT_HEIGHT, r=FILLET_RADIUS), BASE_THICKNESS * 3, both=True, on=s3d.Frame((0, SLOT_OFFSET_Y, 0)))
plate = s3d.cut(plate, slot_tool)
plate = s3d.hole(plate, BLIND_HOLE_DIAMETER, depth=BLIND_HOLE_DEPTH, on=s3d.Frame((0, 0, BASE_THICKNESS)))
plate = s3d.hole(plate, MOUNT_HOLE_DIAMETER, on=s3d.grid(2, 1, MOUNT_HOLE_SPACING).move(y=MOUNT_HOLE_OFFSET_Y))
plate = s3d.pocket(plate, s3d.rect(RIB_THICKNESS, RIB_HEIGHT), depth=RIB_DEPTH, on=s3d.grid(6, 1, RIB_SPACING, on=plate.face("top")))