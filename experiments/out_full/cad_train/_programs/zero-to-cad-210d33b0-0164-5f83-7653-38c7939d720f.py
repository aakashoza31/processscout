import sand3d as s3d

OUTER_DIA = 80.0
THICKNESS = 10.0
INNER_DIA = 30.0
SLOT_WIDTH = 8.0
SLOT_CLEARANCE = 2.0
SLOT_CHAMFER = 0.5
RIB_THICKNESS = 4.0
RIB_HEIGHT = 2.0
MOUNT_HOLE_DIA = 5.0
MOUNT_HOLE_OFFSET = 15.0

plate = s3d.extrude("Part", s3d.circle(OUTER_DIA), THICKNESS)
s3d.hole(plate, INNER_DIA)
slot_inner_stop = INNER_DIA / 2 + 2 * SLOT_CLEARANCE
slot_outer_stop = OUTER_DIA / 2 - SLOT_CLEARANCE
slot_length = slot_outer_stop - slot_inner_stop
slot_center_radius = (slot_inner_stop + slot_outer_stop) / 2
slot_tool = s3d.extrude("slot cutter", s3d.rect(SLOT_WIDTH, slot_length), THICKNESS + 2)
slot_tool = s3d.at(slot_tool, z=-1)
slot_tools = s3d.at(slot_tool, on=s3d.ring(3, slot_center_radius))
s3d.cut(plate, slot_tools)
s3d.hole(plate, MOUNT_HOLE_DIA, on=s3d.ring(4, MOUNT_HOLE_OFFSET))