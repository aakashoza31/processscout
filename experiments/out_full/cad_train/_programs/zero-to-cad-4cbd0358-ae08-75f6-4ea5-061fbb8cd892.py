import sand3d as s3d

LEAF_OUTER_RADIUS = 20.0
PIN_RADIUS = 4.0
LEAF_WIDTH = 30.0
GROOVE_DEPTH = 5.0
GROOVE_WIDTH = LEAF_WIDTH * 0.8
FILLET_RADIUS = 0.8
MOUNT_HOLE_DIAMETER = 3.0
MOUNT_HOLE_OFFSET = 8.0

leaf = s3d.cylinder("leaf", LEAF_OUTER_RADIUS * 2, LEAF_WIDTH)
s3d.fillet(s3d.hole(leaf, PIN_RADIUS * 2, depth=LEAF_WIDTH * 0.8), FILLET_RADIUS, edges="top bottom")
groove = s3d.at(s3d.box("groove", GROOVE_WIDTH, LEAF_WIDTH * 2, GROOVE_DEPTH * 2), x=LEAF_OUTER_RADIUS - GROOVE_DEPTH, z=LEAF_WIDTH / 2 - GROOVE_DEPTH)
s3d.cut(leaf, groove)
mount_hole = s3d.at(s3d.cylinder("mount_hole_tool", MOUNT_HOLE_DIAMETER, LEAF_WIDTH * 2), rx=90)
s3d.cut(leaf, s3d.at(mount_hole, z=LEAF_WIDTH / 2 - MOUNT_HOLE_OFFSET), s3d.at(s3d.copy(mount_hole), z=LEAF_WIDTH / 2 + MOUNT_HOLE_OFFSET))