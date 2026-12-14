import sand3d as s3d

OUTER_DIAMETER = 80.0
GEAR_LENGTH = 60.0
WALL_THICKNESS = 5.0
RELIEF_CHAMFER = 2.0
MOUNT_HOLE_DIAMETER = 5.0
MOUNT_HOLE_COUNT = 4
MOUNT_HOLE_PATTERN_RADIUS = 33.0
CAVITY_DIAMETER = 70.0
CAVITY_HEIGHT = 50.0

body = s3d.cylinder("Enclosed cylindrical shell", OUTER_DIAMETER, GEAR_LENGTH)
s3d.chamfer(body, RELIEF_CHAMFER, angle=30, edges=["top", "bottom"])
cavity = s3d.at(s3d.cylinder("internal cavity", CAVITY_DIAMETER, CAVITY_HEIGHT), z=WALL_THICKNESS)
s3d.cut(body, cavity)
s3d.hole(body, MOUNT_HOLE_DIAMETER, on=s3d.ring(MOUNT_HOLE_COUNT, MOUNT_HOLE_PATTERN_RADIUS))