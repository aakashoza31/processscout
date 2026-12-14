import sand3d as s3d

OUTER_RADIUS = 30
WALL_THICKNESS = 5
INNER_RADIUS = OUTER_RADIUS - WALL_THICKNESS
HEIGHT = 20
OUTER_FILLET = 2
CHAMFER_SIZE = 1
SLOT_WIDTH = 12
SLOT_DEPTH = WALL_THICKNESS + 0.5
MOUNT_HOLE_DIAMETER = 4
MOUNT_HOLE_SPACING = 30
RIB_HEIGHT = 8
RIB_THICKNESS = 3
RIB_COUNT = 3

part = s3d.extrude("Part", s3d.polygon(128, 2 * OUTER_RADIUS), HEIGHT)
slot_width_x = SLOT_DEPTH + WALL_THICKNESS
slot = s3d.at(s3d.box("slot", slot_width_x, SLOT_WIDTH, HEIGHT), x=OUTER_RADIUS)
s3d.cut(part, slot)
s3d.hole(part, MOUNT_HOLE_DIAMETER, on=s3d.grid(2, 1, MOUNT_HOLE_SPACING))
s3d.fillet(part, OUTER_FILLET, edges="top")
s3d.chamfer(part, CHAMFER_SIZE, edges="bottom")