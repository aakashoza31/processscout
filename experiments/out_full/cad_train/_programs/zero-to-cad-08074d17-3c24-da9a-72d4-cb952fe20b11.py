import sand3d as s3d
import math
OUTER_DIAMETER = 80.0
INNER_DIAMETER = 40.0
THICKNESS = 5.0
SLOT_WIDTH = 5.0
SLOT_LENGTH = 12.0
SLOT_COUNT = 12
MOUNT_HOLE_DIAMETER = 4.0
MOUNT_HOLE_COUNT = 4
MOUNT_OFFSET = 8.0
CENTRAL_HOLE_DIAMETER = 10.0
CHAMFER_ANGLE_DEG = 30.0
chamfer_distance = THICKNESS * math.tan(math.radians(CHAMFER_ANGLE_DEG))
outer_radius = OUTER_DIAMETER / 2
inner_radius = INNER_DIAMETER / 2
body = s3d.revolve("Annular body", [(inner_radius, 0), (outer_radius, 0), (outer_radius, THICKNESS - chamfer_distance), (outer_radius - chamfer_distance, THICKNESS), (inner_radius + chamfer_distance, THICKNESS), (inner_radius, THICKNESS - chamfer_distance)])
slot_tool = s3d.extrude("Slot cutter", s3d.rect(SLOT_LENGTH, SLOT_WIDTH), THICKNESS + 1)
slots = s3d.at(slot_tool, x=-SLOT_LENGTH / 2, z=-0.5, on=s3d.ring(SLOT_COUNT, outer_radius - SLOT_LENGTH / 2))
s3d.cut(body, slots)