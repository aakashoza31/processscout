import sand3d as s3d

BRACKET_WIDTH = 70.0
BRACKET_HEIGHT = 50.0
BRACKET_THICKNESS = 10.0
WALL_THICKNESS = 4.0
POCKET_MARGIN = 5.0
POCKET_DEPTH = 4.0
RIB_WIDTH = 12.0
RIB_THICKNESS = 3.0
RIB_HEIGHT = 6.0
COUNTERSINK_HOLE_DIAMETER = 5.0
COUNTERSINK_DIAMETER = 8.5
COUNTERSINK_DEPTH = 2.0
MOUNT_HOLE_DIAMETER = 4.0
MOUNT_HOLE_SPACING_X = 55.0
MOUNT_HOLE_SPACING_Y = 35.0
CHAMFER_SIZE = 0.8

base = s3d.box("Bracket", BRACKET_WIDTH, BRACKET_HEIGHT, BRACKET_THICKNESS)
void = s3d.at(s3d.box("Interior void", BRACKET_WIDTH - 2 * WALL_THICKNESS, BRACKET_HEIGHT - 2 * WALL_THICKNESS, BRACKET_THICKNESS + 2), z=-1)
s3d.cut(base, void)
rib = s3d.extrude("Rib", s3d.rect(RIB_THICKNESS, RIB_WIDTH), RIB_HEIGHT)
rib_a = s3d.at(s3d.copy(rib), x=29.5, y=0, z=9.5)
rib_b = s3d.at(s3d.copy(rib), x=-14.75, y=25.547, z=9.5, rz=120)
rib_c = s3d.at(rib, x=-14.75, y=-25.547, z=9.5, rz=240)
s3d.join(base, rib_a, rib_b, rib_c)
s3d.chamfer(base, CHAMFER_SIZE, edges="all", angle=30)