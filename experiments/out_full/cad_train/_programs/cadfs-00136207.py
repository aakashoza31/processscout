import sand3d as s3d
import math

BASE_RADIUS = 29.44
HEIGHT = 10.16
DRAFT_ANGLE = 25
HOLE_DIAMETER = 16.51
HOLE_DEPTH = 6.731
TOP_RADIUS = BASE_RADIUS - HEIGHT * math.tan(math.radians(DRAFT_ANGLE))

profile = s3d.circle(2 * BASE_RADIUS)
disk = s3d.extrude("Drafted disk", profile, HEIGHT, taper=DRAFT_ANGLE)
s3d.hole(disk, HOLE_DIAMETER, depth=HOLE_DEPTH, on=disk.face("top"))