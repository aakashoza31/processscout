import sand3d as s3d
import math

OUTER_WIDTH = 80.0
OUTER_HEIGHT = 50.0
DEPTH = 100.0
WALL_THICKNESS = 3.0
BOTTOM_THICKNESS = 4.0
EDGE_CHAMFER = 0.8
MOUNT_HOLE_DIAMETER = 4.0
MOUNT_HEAD_DIAMETER = 8.0
MOUNT_HEAD_ANGLE = 90
MOUNT_HOLE_DEPTH = 10.0
MOUNT_EDGE_OFFSET = 15.0
VENT_SLOT_WIDTH = 2.0
VENT_SLOT_HEIGHT = 8.0
VENT_SLOT_SPACING = 6.0
VENT_MARGIN = 5.0
VENT_DEPTH = 5.0
RIB_COUNT = 3
RIB_THICKNESS = 2.0
RIB_WIDTH = 80.0 - 2 * 3.0
RIB_HEIGHT = 20.0

body = s3d.box("Enclosure", OUTER_WIDTH, OUTER_HEIGHT, DEPTH)
s3d.chamfer(body, EDGE_CHAMFER, angle=30)
cavity = s3d.at(s3d.box("Cavity", OUTER_WIDTH - 2 * WALL_THICKNESS, OUTER_HEIGHT - 2 * WALL_THICKNESS, DEPTH - BOTTOM_THICKNESS + 2), z=BOTTOM_THICKNESS)
s3d.cut(body, cavity)
s3d.hole(body, MOUNT_HOLE_DIAMETER, depth=MOUNT_HOLE_DEPTH, on=s3d.Frame((0, 0, 0)).move(x=-OUTER_WIDTH / 2 + MOUNT_EDGE_OFFSET), csk=(MOUNT_HEAD_DIAMETER, MOUNT_HEAD_ANGLE))
s3d.hole(body, MOUNT_HOLE_DIAMETER, depth=MOUNT_HOLE_DEPTH, on=s3d.Frame((0, 0, 0)).move(x=OUTER_WIDTH / 2 - MOUNT_EDGE_OFFSET), csk=(MOUNT_HEAD_DIAMETER, MOUNT_HEAD_ANGLE))
slot_pitch = VENT_SLOT_HEIGHT + VENT_SLOT_SPACING
slot_count = int((OUTER_HEIGHT - 2 * VENT_MARGIN) // slot_pitch)
for y in [-OUTER_HEIGHT / 2 + VENT_MARGIN + VENT_SLOT_HEIGHT / 2, -OUTER_HEIGHT / 2 + VENT_MARGIN + VENT_SLOT_HEIGHT / 2 + slot_pitch]:
    vent = s3d.box("Vent", VENT_DEPTH + 2, VENT_SLOT_WIDTH, VENT_SLOT_HEIGHT)
    vent = s3d.at(vent, x=OUTER_WIDTH / 2 - VENT_DEPTH / 2, y=y, z=DEPTH / 2 + y)
    vent2 = s3d.transform(s3d.copy(vent), mirror="x")
    s3d.cut(body, vent, vent2)
spacing_y = (OUTER_HEIGHT - 2 * WALL_THICKNESS - RIB_THICKNESS) / (RIB_COUNT - 1)
rib = s3d.box("Interior rib", RIB_WIDTH, RIB_THICKNESS, DEPTH - BOTTOM_THICKNESS)
ribs = [s3d.at(s3d.copy(rib), y=-OUTER_HEIGHT / 2 + WALL_THICKNESS + RIB_THICKNESS / 2 + i * spacing_y, z=BOTTOM_THICKNESS) for i in range(RIB_COUNT)]
s3d.join(body, ribs)
s3d.delete(rib)