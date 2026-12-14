import sand3d as s3d
import math

BOTTOM_RADIUS = 30.0
TOP_RADIUS = 20.0
HEIGHT = 40.0
CENTRAL_HOLE_DIAMETER = 5.0
POCKET_RADIUS = 12.0
POCKET_DEPTH = 8.0
CHAMFER = 1.0
MOUNT_HOLE_DIAMETER = 4.0
MOUNT_HOLE_COUNT = 6
MOUNT_HOLE_CIRCLE_RADIUS = 25.0

part = s3d.extrude("Part", s3d.circle(BOTTOM_RADIUS * 2), HEIGHT, taper=math.degrees(math.atan((BOTTOM_RADIUS - TOP_RADIUS) / HEIGHT)))
s3d.hole(part, CENTRAL_HOLE_DIAMETER)
s3d.hole(part, MOUNT_HOLE_DIAMETER, on=s3d.ring(MOUNT_HOLE_COUNT, MOUNT_HOLE_CIRCLE_RADIUS))
s3d.pocket(part, s3d.circle(POCKET_RADIUS * 2), depth=POCKET_DEPTH, on=part.face("top"))
s3d.chamfer(part, CHAMFER, edges="top")