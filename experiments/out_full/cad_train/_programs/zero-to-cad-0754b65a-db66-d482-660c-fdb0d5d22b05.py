import sand3d as s3d

OUTER_WIDTH = 80.0
OUTER_HEIGHT = 60.0
OUTER_DEPTH = 20.0
WALL_THICKNESS = 2.0
RIB_HEIGHT = 3.0
RIB_OFFSET = 0.5
WIRE_HOLE_DIAMETER = 6.0
WIRE_HOLE_CHAMFER = 0.5
MOUNT_HOLE_DIAMETER = 3.0
MOUNT_HOLE_SPACING_X = 40.0
MOUNT_HOLE_SPACING_Y = 20.0

base = s3d.box("Base", OUTER_WIDTH, OUTER_HEIGHT, OUTER_DEPTH)
interior = s3d.at(s3d.box("Interior", OUTER_WIDTH - 2 * WALL_THICKNESS, OUTER_HEIGHT - 2 * WALL_THICKNESS, OUTER_DEPTH - 2 * WALL_THICKNESS), z=WALL_THICKNESS)
s3d.cut(base, interior)
rib = s3d.at(s3d.box("Rib", OUTER_WIDTH, OUTER_HEIGHT, RIB_HEIGHT), z=OUTER_DEPTH)
s3d.join(base, rib)
rib_opening_height = RIB_HEIGHT + WALL_THICKNESS + RIB_HEIGHT + 2.0
rib_opening_bottom = OUTER_DEPTH + RIB_HEIGHT / 2 - rib_opening_height / 2
rib_opening = s3d.at(s3d.box("Rib opening", OUTER_WIDTH - 2 * RIB_OFFSET, OUTER_HEIGHT - 2 * RIB_OFFSET, rib_opening_height), z=rib_opening_bottom)
s3d.cut(base, rib_opening)
wire_cutter_depth = WALL_THICKNESS + WALL_THICKNESS + RIB_HEIGHT + 2.0
wire_tool = s3d.at(s3d.cylinder("Wire opening", WIRE_HOLE_DIAMETER, wire_cutter_depth), x=OUTER_WIDTH / 2 - wire_cutter_depth / 2, z=OUTER_DEPTH / 2, ry=90)
s3d.cut(base, wire_tool)
mount_hole_depth = OUTER_DEPTH + RIB_HEIGHT + WALL_THICKNESS + RIB_HEIGHT + 2.0
s3d.hole(base, MOUNT_HOLE_DIAMETER, depth=mount_hole_depth, on=s3d.grid(2, 2, MOUNT_HOLE_SPACING_X, MOUNT_HOLE_SPACING_Y))