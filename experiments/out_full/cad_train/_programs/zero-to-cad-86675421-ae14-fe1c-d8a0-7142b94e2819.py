import sand3d as s3d
import math
OUTER_FLAT_TO_FLAT = 80.0
THICKNESS = 8.0
HOLE_DIAMETER = 20.0
BLIND_HOLE_DEPTH = 6.0
CHAMFER = 2.0
NOTCH_WIDTH = 5.0
NOTCH_DEPTH = 2.0
RIB_WIDTH = 4.0
RIB_HEIGHT = 6.0
MOUNT_HOLE_DIAMETER = 6.0
MOUNT_RADIUS = 30.0
MOUNT_ANGLE_STEP = 120
outer_radius = OUTER_FLAT_TO_FLAT / (2 * math.cos(math.pi / 6))
plate = s3d.extrude("Part", s3d.polygon(6, 2 * outer_radius), THICKNESS)
s3d.chamfer(plate, CHAMFER, edges="side")
notch = s3d.extrude("notch", s3d.rect(NOTCH_WIDTH, THICKNESS + 2), NOTCH_DEPTH)
notch = s3d.at(notch, z=-NOTCH_DEPTH / 2, y=-THICKNESS / 2 - 1)
s3d.cut(plate, s3d.at(notch, on=s3d.ring(6, outer_radius - NOTCH_WIDTH / 2)))
s3d.hole(plate, HOLE_DIAMETER, depth=BLIND_HOLE_DEPTH, on=(0, 0))
s3d.hole(plate, MOUNT_HOLE_DIAMETER, on=s3d.ring(1, MOUNT_RADIUS))
