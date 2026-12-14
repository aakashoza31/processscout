import sand3d as s3d

PLATE_WIDTH = 100.0
PLATE_HEIGHT = 100.0
PLATE_THICKNESS = 5.0
CENTRAL_SQUARE = 40.0
RIB_CROSS_WIDTH = 25.0
RIB_ARM_LENGTH = 15.0
RIB_THICKNESS = 3.0
SLOT_WIDTH = 10.0
SLOT_LENGTH = 30.0
SLOT_OFFSET = 30.0
EDGE_CHAMFER = 2.0
RIB_CHAMFER = 0.5
MOUNT_HOLE_DIA = 6.0
MOUNT_HOLE_OFFSET = 35.0

plate = s3d.extrude("Plate", s3d.poly([
    (-PLATE_WIDTH / 2, -CENTRAL_SQUARE / 2),
    (-CENTRAL_SQUARE / 2, -CENTRAL_SQUARE / 2),
    (-CENTRAL_SQUARE / 2, -PLATE_HEIGHT / 2),
    (CENTRAL_SQUARE / 2, -PLATE_HEIGHT / 2),
    (CENTRAL_SQUARE / 2, -CENTRAL_SQUARE / 2),
    (PLATE_WIDTH / 2, -CENTRAL_SQUARE / 2),
    (PLATE_WIDTH / 2, CENTRAL_SQUARE / 2),
    (CENTRAL_SQUARE / 2, CENTRAL_SQUARE / 2),
    (CENTRAL_SQUARE / 2, PLATE_HEIGHT / 2),
    (-CENTRAL_SQUARE / 2, PLATE_HEIGHT / 2),
    (-CENTRAL_SQUARE / 2, CENTRAL_SQUARE / 2),
    (-PLATE_WIDTH / 2, CENTRAL_SQUARE / 2),
]), PLATE_THICKNESS)

slot = s3d.extrude("Slot tool", s3d.rect(SLOT_LENGTH, SLOT_WIDTH), PLATE_THICKNESS)
slot_tools = [
    s3d.at(slot, x=SLOT_OFFSET, rz=90),
    s3d.at(s3d.copy(slot), x=-SLOT_OFFSET, rz=90),
    s3d.at(s3d.copy(slot), y=SLOT_OFFSET),
    s3d.at(s3d.copy(slot), y=-SLOT_OFFSET),
]
s3d.cut(plate, slot_tools)
s3d.chamfer(plate, EDGE_CHAMFER, edges="side")
s3d.hole(plate, MOUNT_HOLE_DIA, on=s3d.ring(4, PLATE_WIDTH / 2 - MOUNT_HOLE_OFFSET))