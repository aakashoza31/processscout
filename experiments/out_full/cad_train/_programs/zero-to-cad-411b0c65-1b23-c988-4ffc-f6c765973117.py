import sand3d as s3d

TOTAL_ARM_LENGTH = 80.0
ARM_WIDTH = 20.0
FRAME_THICKNESS = 10.0
WALL_THICKNESS = 2.0
HOLE_DIAMETER = 6.0
HOLE_MARGIN = 3.0
CHAMFER_SIZE = 0.5
HUB_RADIUS = 8.0
HUB_HEIGHT = 5.0
RIB_WIDTH = 4.0
RIB_HEIGHT = 3.0
RIB_OFFSET_FRACTION = 0.4
SLOT_LENGTH = 30.0
SLOT_WIDTH = 5.0
SLOT_OFFSET = 10.0

cross_profile = s3d.poly([(-ARM_WIDTH / 2, -TOTAL_ARM_LENGTH / 2), (ARM_WIDTH / 2, -TOTAL_ARM_LENGTH / 2), (ARM_WIDTH / 2, -ARM_WIDTH / 2), (TOTAL_ARM_LENGTH / 2, -ARM_WIDTH / 2), (TOTAL_ARM_LENGTH / 2, ARM_WIDTH / 2), (ARM_WIDTH / 2, ARM_WIDTH / 2), (ARM_WIDTH / 2, TOTAL_ARM_LENGTH / 2), (-ARM_WIDTH / 2, TOTAL_ARM_LENGTH / 2), (-ARM_WIDTH / 2, ARM_WIDTH / 2), (-TOTAL_ARM_LENGTH / 2, ARM_WIDTH / 2), (-TOTAL_ARM_LENGTH / 2, -ARM_WIDTH / 2), (-ARM_WIDTH / 2, -ARM_WIDTH / 2)])
frame = s3d.extrude("Cross frame", cross_profile, FRAME_THICKNESS)
s3d.chamfer(frame, CHAMFER_SIZE, angle=30)
end_offset = TOTAL_ARM_LENGTH / 2 - WALL_THICKNESS - HOLE_MARGIN
s3d.hole(frame, HOLE_DIAMETER, on=s3d.ring(4, end_offset, start=0, angle=360))
hub = s3d.at(s3d.cylinder("Central hub", 2 * HUB_RADIUS, HUB_HEIGHT), z=FRAME_THICKNESS)
s3d.join(frame, hub)
rib_offset = TOTAL_ARM_LENGTH * RIB_OFFSET_FRACTION
x_ribs = s3d.at(s3d.box("X ribs", RIB_WIDTH, RIB_HEIGHT, FRAME_THICKNESS), on=s3d.grid(2, 1, 2 * rib_offset), z=FRAME_THICKNESS / 2)
y_ribs = s3d.at(s3d.box("Y ribs", RIB_WIDTH, RIB_HEIGHT, FRAME_THICKNESS), on=s3d.grid(1, 2, 0, 2 * rib_offset), z=FRAME_THICKNESS / 2, rz=90)
s3d.join(frame, x_ribs, y_ribs)
slot_center_offset = TOTAL_ARM_LENGTH / 2 - WALL_THICKNESS - SLOT_WIDTH / 2
slots_y = s3d.at(s3d.box("Vertical slot cutters", SLOT_WIDTH, SLOT_LENGTH, FRAME_THICKNESS + FRAME_THICKNESS), on=s3d.grid(1, 2, 0, 2 * slot_center_offset))
slots_x = s3d.at(s3d.box("Horizontal slot cutters", SLOT_LENGTH, SLOT_WIDTH, FRAME_THICKNESS + FRAME_THICKNESS), on=s3d.grid(2, 1, 2 * slot_center_offset))
s3d.cut(frame, slots_y, slots_x)