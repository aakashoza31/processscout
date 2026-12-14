import sand3d as s3d
BORE_DIAMETER = 14.0
OUTER_DIAMETER = 30.0
COLLAR_LENGTH = 30.0
KEY_WIDTH = 9.0
KEY_DEPTH = 6.0
KEY_CHAMFER = 0.5
RELIEF_RADIUS = 1.0
MOUNT_HOLE_DIAMETER = 5.0
MOUNT_HOLE_DISTANCE = 20.0
MOUNT_HOLE_OFFSET = 5.0
outer_radius = OUTER_DIAMETER / 2
clearance = COLLAR_LENGTH / 10
collar = s3d.cylinder("collar", OUTER_DIAMETER, COLLAR_LENGTH)
s3d.hole(collar, BORE_DIAMETER)
keyway_profile = s3d.poly([(outer_radius - KEY_DEPTH + KEY_CHAMFER, -KEY_WIDTH / 2), (outer_radius + clearance - KEY_CHAMFER, -KEY_WIDTH / 2), (outer_radius + clearance, -KEY_WIDTH / 2 + KEY_CHAMFER), (outer_radius + clearance, KEY_WIDTH / 2 - KEY_CHAMFER), (outer_radius + clearance - KEY_CHAMFER, KEY_WIDTH / 2), (outer_radius - KEY_DEPTH + KEY_CHAMFER, KEY_WIDTH / 2), (outer_radius - KEY_DEPTH, KEY_WIDTH / 2 - KEY_CHAMFER), (outer_radius - KEY_DEPTH, -KEY_WIDTH / 2 + KEY_CHAMFER)])
keyway = s3d.extrude("keyway", keyway_profile, COLLAR_LENGTH)
s3d.cut(collar, keyway)
s3d.hole(collar, MOUNT_HOLE_DIAMETER, on=s3d.grid(2, 2, MOUNT_HOLE_DISTANCE, 2 * MOUNT_HOLE_OFFSET))