import sand3d as s3d
OUTER_WIDTH = 50.0
OUTER_HEIGHT = 30.0
WALL_THICKNESS = 5.0
LENGTH = 100.0
KEYWAY_WIDTH = 8.0
KEYWAY_DEPTH = 4.0
CHAMFER_SIZE = 1.0
MOUNT_HOLE_DIA = 4.0
MOUNT_HOLE_SPACING = 30.0
RIB_THICKNESS = 3.0
RIB_EXTENSION = 5.0

section = s3d.poly([(0, CHAMFER_SIZE), (0, OUTER_HEIGHT - CHAMFER_SIZE), (CHAMFER_SIZE, OUTER_HEIGHT), (OUTER_WIDTH - CHAMFER_SIZE, OUTER_HEIGHT), (OUTER_WIDTH, OUTER_HEIGHT - CHAMFER_SIZE), (OUTER_WIDTH, WALL_THICKNESS), (WALL_THICKNESS, WALL_THICKNESS), (WALL_THICKNESS, 0), (CHAMFER_SIZE, 0)])
base = s3d.extrude("Base", section, LENGTH)
rib_height = OUTER_HEIGHT - 2 * WALL_THICKNESS
inner_rib = s3d.at(s3d.box("InnerRib", RIB_EXTENSION, RIB_THICKNESS, rib_height), x=OUTER_WIDTH - RIB_EXTENSION / 2, y=OUTER_HEIGHT / 2, z=(LENGTH-rib_height)/2)
outer_rib = s3d.at(s3d.box("OuterRib", RIB_EXTENSION, RIB_THICKNESS, rib_height), x=RIB_EXTENSION / 2, y=OUTER_HEIGHT / 2, z=(LENGTH-rib_height)/2)
s3d.join(base, inner_rib, outer_rib)
keyway_tool_depth = KEYWAY_DEPTH + WALL_THICKNESS
keyway = s3d.at(s3d.box("KeywayCutter", keyway_tool_depth, LENGTH, KEYWAY_WIDTH), x=OUTER_WIDTH - KEYWAY_DEPTH + keyway_tool_depth/2, y=OUTER_HEIGHT/2, z=LENGTH/2)
s3d.cut(base, keyway)
s3d.at(base, x=-OUTER_WIDTH/2, y=-OUTER_HEIGHT/2)
hole_frame = s3d.Frame((0, 0, LENGTH/2), normal=(0, 1, 0))
s3d.hole(base, MOUNT_HOLE_DIA, on=s3d.grid(2, 1, MOUNT_HOLE_SPACING, on=hole_frame))
