import sand3d as s3d

BLOCK_LENGTH = 80.0
BLOCK_WIDTH = 40.0
BLOCK_HEIGHT = 20.0
OUTER_RADIUS = 8.0
INNER_RADIUS = 5.0
GUIDE_HEIGHT = 15.0
SEAT_DEPTH = 5.0
FILLET_RADIUS = 1.0
POCKET_WIDTH = 20.0
POCKET_DEPTH = 6.0
MOUNT_HOLE_DIAMETER = 5.0
MOUNT_HOLE_OFFSET = 10.0

base = s3d.box("Base", BLOCK_LENGTH, BLOCK_WIDTH, BLOCK_HEIGHT)
cavity_bottom = BLOCK_HEIGHT - GUIDE_HEIGHT / 2
cavity_kink = cavity_bottom + GUIDE_HEIGHT - SEAT_DEPTH
cavity_tip = cavity_bottom + GUIDE_HEIGHT
cavity = s3d.revolve("Guide cavity", [(OUTER_RADIUS, cavity_bottom), (INNER_RADIUS, cavity_kink), (0, cavity_tip)])
s3d.cut(base, cavity)
pocket = s3d.at(s3d.box("Pocket tool", POCKET_WIDTH, POCKET_DEPTH, POCKET_DEPTH + 2), z=BLOCK_HEIGHT - POCKET_DEPTH - 1)
s3d.cut(base, pocket)
s3d.fillet(base, FILLET_RADIUS, edges="side")
hole_y = -BLOCK_WIDTH / 2 + MOUNT_HOLE_OFFSET
hole_z = BLOCK_HEIGHT / 4
side_frame = s3d.Frame((0, hole_y, hole_z), normal=(1, 0, 0))
s3d.hole(base, MOUNT_HOLE_DIAMETER, depth=BLOCK_LENGTH + 2, on=[side_frame, side_frame.move(z=-2 * hole_z)])