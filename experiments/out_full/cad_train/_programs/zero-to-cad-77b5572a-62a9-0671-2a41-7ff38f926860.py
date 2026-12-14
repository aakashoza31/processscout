import sand3d as s3d

BRACKET_LENGTH = 80.0
BRACKET_WIDTH = 40.0
BRACKET_THICKNESS = 8.0
RIB_THICKNESS = 4.0
RIB_HEIGHT = 12.0
RIB_SPACING = 20.0
HOLE_DIAMETER = 6.0
HOLE_DEPTH = 6.0
HOLE_OFFSET_X = 20.0
MOUNT_HOLE_DIAMETER = 8.0
MOUNT_OFFSET = 5.0
CHAMFER_SIZE = 0.8

base = s3d.at(s3d.extrude("Bracket", s3d.rect(BRACKET_LENGTH, BRACKET_WIDTH, chamfer=CHAMFER_SIZE), BRACKET_THICKNESS), z=6)
s3d.hole(base, MOUNT_HOLE_DIAMETER, on=s3d.grid(2, 2, BRACKET_LENGTH - 2 * MOUNT_OFFSET, BRACKET_WIDTH - 2 * MOUNT_OFFSET))
s3d.hole(base, HOLE_DIAMETER, on=base.face("bottom").move(x=HOLE_OFFSET_X), depth=HOLE_DEPTH)
side_ribs = s3d.at(s3d.box("side rib", RIB_THICKNESS, BRACKET_WIDTH, RIB_HEIGHT), on=s3d.grid(2, 1, BRACKET_LENGTH - RIB_THICKNESS))
s3d.join(base, side_ribs)
long_ribs = s3d.at(s3d.box("long rib", RIB_THICKNESS, BRACKET_WIDTH, RIB_HEIGHT), on=s3d.grid(3, 1, RIB_SPACING).move(x=-RIB_SPACING / 4, z=2))
s3d.join(base, long_ribs)