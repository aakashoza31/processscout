import sand3d as s3d

OUTER_LENGTH = 80.0
OUTER_WIDTH = 60.0
LID_THICKNESS = 5.0
RIB_HEIGHT = 3.0
RIB_WIDTH = 4.0
GROOVE_DEPTH = 1.5
GROOVE_WIDTH = 2.0
WALL_CHAMFER = 0.5
MOUNT_HOLE_DIAMETER = 3.0
MOUNT_HOLE_SPACING_X = 30.0
MOUNT_HOLE_SPACING_Y = 20.0

lid = s3d.extrude("lid", s3d.rect(OUTER_LENGTH, OUTER_WIDTH, chamfer=WALL_CHAMFER), LID_THICKNESS)
rib_outer = s3d.extrude("rib_outer", s3d.rect(OUTER_LENGTH + 2 * RIB_WIDTH, OUTER_WIDTH + 2 * RIB_WIDTH, chamfer=WALL_CHAMFER), RIB_HEIGHT)
rib_inner = s3d.extrude("rib_inner", s3d.rect(OUTER_LENGTH, OUTER_WIDTH, chamfer=WALL_CHAMFER), RIB_HEIGHT)
rib = s3d.cut(rib_outer, rib_inner)
s3d.join(lid, rib)
groove_outer = s3d.extrude("groove_outer", s3d.rect(OUTER_LENGTH - 2 * GROOVE_WIDTH, OUTER_WIDTH - 2 * GROOVE_WIDTH, chamfer=WALL_CHAMFER), GROOVE_DEPTH)
groove_inner = s3d.extrude("groove_inner", s3d.rect(OUTER_LENGTH - 4 * GROOVE_WIDTH, OUTER_WIDTH - 4 * GROOVE_WIDTH, chamfer=WALL_CHAMFER), GROOVE_DEPTH)
groove = s3d.cut(groove_outer, groove_inner)
s3d.cut(lid, groove)
s3d.hole(lid, MOUNT_HOLE_DIAMETER, on=s3d.grid(2, 2, MOUNT_HOLE_SPACING_X, MOUNT_HOLE_SPACING_Y).move(x=-MOUNT_HOLE_SPACING_X / 2, y=-MOUNT_HOLE_SPACING_Y / 2))