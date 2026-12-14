import sand3d as s3d

PLATE_WIDTH = 80.0
PLATE_HEIGHT = 40.0
PLATE_THICKNESS = 5.0
CORNER_RADIUS = 6.0
CHAMFER_DISTANCE = 0.8
HINGE_DIAMETER = 16.0
SLOT_LENGTH = 30.0
SLOT_WIDTH = 5.0
SLOT_OFFSET_Y = 12.0
MOUNT_HOLE_DIAMETER = 5.0
MOUNT_OFFSET_X = 30.0
RIB_WIDTH = 10.0
RIB_HEIGHT = 15.0
RIB_THICKNESS = 2.0

plate = s3d.extrude("Plate", s3d.rect(PLATE_WIDTH, PLATE_HEIGHT, r=CORNER_RADIUS), PLATE_THICKNESS)
s3d.hole(plate, HINGE_DIAMETER)
slot_tool = s3d.extrude("Slot cutter", s3d.slot(SLOT_LENGTH, SLOT_WIDTH), PLATE_THICKNESS + RIB_THICKNESS + 2)
slot_frames = [s3d.Frame((0, SLOT_OFFSET_Y, -1)), s3d.Frame((0, -SLOT_OFFSET_Y, -1))]
s3d.cut(plate, s3d.at(slot_tool, on=slot_frames))
s3d.hole(plate, MOUNT_HOLE_DIAMETER, on=s3d.grid(2, 1, 2 * MOUNT_OFFSET_X))
rib = s3d.at(s3d.box("Rib", RIB_WIDTH, RIB_HEIGHT, RIB_THICKNESS), z=PLATE_THICKNESS)
s3d.join(plate, rib)
s3d.chamfer(plate, CHAMFER_DISTANCE, edges="side")