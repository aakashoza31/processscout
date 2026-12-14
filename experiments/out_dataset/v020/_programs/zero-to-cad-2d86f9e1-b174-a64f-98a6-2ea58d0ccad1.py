import sand3d as s3d

PLATE_LENGTH = 100
PLATE_WIDTH = 80
PLATE_THICKNESS = 5
CENTRAL_HOLE_DIAMETER = 12
SLOT_WIDTH = 5
SLOT_LENGTH = 40
SLOT_ANGLE = 15
CHAMFER_SIZE = 1
RIB_HEIGHT = 2
RIB_THICKNESS = 3
RIB_SPACING = 15
MOUNT_HOLE_DIAMETER = 6
MOUNT_HOLE_OFFSET = 10

plate = s3d.extrude("plate", s3d.rect(PLATE_LENGTH, PLATE_WIDTH, chamfer=CHAMFER_SIZE), PLATE_THICKNESS)
s3d.hole(plate, CENTRAL_HOLE_DIAMETER)
slot_tool = s3d.extrude("slot cutter", s3d.rect(SLOT_LENGTH, SLOT_WIDTH), PLATE_THICKNESS * 2)
slots = [
    s3d.at(s3d.copy(slot_tool), x=-PLATE_LENGTH / 4, y=-PLATE_WIDTH / 4, rz=SLOT_ANGLE),
    s3d.at(s3d.copy(slot_tool), rz=-SLOT_ANGLE),
    s3d.at(s3d.copy(slot_tool), x=PLATE_LENGTH / 4, y=PLATE_WIDTH / 4, rz=SLOT_ANGLE),
]
s3d.delete(slot_tool)
s3d.cut(plate, slots)
rib = s3d.extrude("rib", s3d.rect(RIB_THICKNESS, RIB_THICKNESS), PLATE_THICKNESS + RIB_HEIGHT)
ribs = s3d.at(rib, on=s3d.grid(6, 4, RIB_SPACING, RIB_SPACING).move(x=RIB_SPACING / 6, y=-RIB_SPACING / 6))
s3d.join(plate, ribs)
s3d.hole(plate, MOUNT_HOLE_DIAMETER, on=s3d.grid(2, 2, PLATE_LENGTH - 2 * MOUNT_HOLE_OFFSET, PLATE_WIDTH - 2 * MOUNT_HOLE_OFFSET))