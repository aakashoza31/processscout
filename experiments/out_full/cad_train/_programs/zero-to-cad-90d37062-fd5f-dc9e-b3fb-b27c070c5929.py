import sand3d as s3d
import math

PULLEY_WIDTH = 20.0
OUTER_DIAMETER = 60.0
INNER_DIAMETER = 30.0
CENTRAL_HOLE_DIAMETER = 10.0
GROOVE_DEPTH = 5.0
GROOVE_ANGLE_DEG = 60.0
CHAMFER_SIZE = 1.0
MOUNT_HOLE_DIAMETER = 4.0
MOUNT_HOLE_OFFSET = 8.0
SLOT_WIDTH = 2.0
SLOT_DEPTH = 5.0

outer_radius = OUTER_DIAMETER / 2
inner_radius = INNER_DIAMETER / 2
groove_width = 2 * GROOVE_DEPTH * math.tan(math.radians(GROOVE_ANGLE_DEG) / 2)
groove_center_offset = PULLEY_WIDTH / 4
slot_offset = outer_radius - GROOVE_DEPTH - 3
pulley = s3d.revolve("Pulley", [
    (inner_radius, 0),
    (outer_radius, 0),
    (outer_radius, PULLEY_WIDTH / 2 - groove_center_offset - groove_width / 2),
    (outer_radius - GROOVE_DEPTH, PULLEY_WIDTH / 2 - groove_center_offset),
    (outer_radius, PULLEY_WIDTH / 2 - groove_center_offset + groove_width / 2),
    (outer_radius, PULLEY_WIDTH / 2 + groove_center_offset - groove_width / 2),
    (outer_radius - GROOVE_DEPTH, PULLEY_WIDTH / 2 + groove_center_offset),
    (outer_radius, PULLEY_WIDTH / 2 + groove_center_offset + groove_width / 2),
    (outer_radius, PULLEY_WIDTH - CHAMFER_SIZE),
    (outer_radius - CHAMFER_SIZE, PULLEY_WIDTH),
    (inner_radius + CHAMFER_SIZE, PULLEY_WIDTH),
    (inner_radius, PULLEY_WIDTH - CHAMFER_SIZE),
])
slot = s3d.extrude("slot cutter", s3d.rect(SLOT_DEPTH, SLOT_WIDTH), PULLEY_WIDTH + 1, both=True)
slot = s3d.at(slot, x=slot_offset + SLOT_DEPTH / 2)
s3d.cut(pulley, slot)