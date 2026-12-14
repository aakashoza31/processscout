import sand3d as s3d

COVER_LENGTH = 80.0
COVER_WIDTH = 50.0
COVER_HEIGHT = 12.0
WALL_THICKNESS = 2.0
OPENING_LENGTH = 40.0
OPENING_WIDTH = 20.0
OPENING_CHAMFER = 0.5
MOUNT_HOLE_DIAMETER = 3.0
MOUNT_HOLE_DEPTH = 1.7
HOLE_MARGIN = WALL_THICKNESS + 2.0
RIB_HEIGHT = 2.0
RIB_WIDTH = 6.0
RIB_THICKNESS = 1.5

cover = s3d.box("Cover", COVER_LENGTH, COVER_WIDTH, COVER_HEIGHT)
cavity = s3d.at(s3d.box("Cavity", COVER_LENGTH - 2 * WALL_THICKNESS, COVER_WIDTH - 2 * WALL_THICKNESS, COVER_HEIGHT - 2 * WALL_THICKNESS), z=WALL_THICKNESS)
s3d.cut(cover, cavity)
cutter_depth = COVER_HEIGHT + 4 * WALL_THICKNESS
opening_cutter = s3d.at(s3d.box("Opening cutter", OPENING_LENGTH, cutter_depth, OPENING_WIDTH + 4 * WALL_THICKNESS), y=COVER_WIDTH / 2 - cutter_depth / 2, z=COVER_HEIGHT / 2)
s3d.chamfer(opening_cutter, OPENING_CHAMFER)
s3d.cut(cover, opening_cutter)
rib = s3d.at(s3d.box("Interior rib", RIB_WIDTH, RIB_HEIGHT, RIB_THICKNESS), y=-COVER_WIDTH / 2 + WALL_THICKNESS + RIB_HEIGHT / 2, z=COVER_HEIGHT / 2)
s3d.join(cover, rib)
hole_x = COVER_LENGTH / 2 - HOLE_MARGIN
hole_y = COVER_WIDTH / 2 - HOLE_MARGIN
s3d.hole(cover, MOUNT_HOLE_DIAMETER, depth=MOUNT_HOLE_DEPTH, on=s3d.grid(2, 2, 2 * hole_x, 2 * hole_y, on=cover.face("top")))