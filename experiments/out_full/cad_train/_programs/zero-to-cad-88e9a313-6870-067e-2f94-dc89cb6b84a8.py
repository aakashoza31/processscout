import sand3d as s3d
import math
OUTER_RADIUS = 45.0
THICKNESS = 10.0
HEIGHT = 20.0
ARC_ANGLE_DEG = 120.0
RIB_WIDTH = 8.0
RIB_HEIGHT = 5.0
HOLE_DIAMETER = 6.0
HOLE_DEPTH = 12.0
CHAMFER = 1.0
INNER_RADIUS = OUTER_RADIUS - THICKNESS
HALF_ANGLE = math.radians(ARC_ANGLE_DEG) / 2
ARC_CENTER_X = (OUTER_RADIUS**2 - INNER_RADIUS**2) / (2 * (OUTER_RADIUS - INNER_RADIUS * math.cos(HALF_ANGLE)))
ARC_RADIUS = OUTER_RADIUS - ARC_CENTER_X
START_ANGLE = math.degrees(math.atan2(-INNER_RADIUS * math.sin(HALF_ANGLE), INNER_RADIUS * math.cos(HALF_ANGLE) - ARC_CENTER_X)) % 360
END_ANGLE = math.degrees(math.atan2(INNER_RADIUS * math.sin(HALF_ANGLE), INNER_RADIUS * math.cos(HALF_ANGLE) - ARC_CENTER_X))
profile = s3d.poly([s3d.arc(center=(ARC_CENTER_X, 0), r=ARC_RADIUS, start=START_ANGLE, end=END_ANGLE + 360), (INNER_RADIUS * math.cos(HALF_ANGLE), INNER_RADIUS * math.sin(HALF_ANGLE))])
block = s3d.extrude("Arc block", profile, HEIGHT)
rib = s3d.at(s3d.box("Raised rib", RIB_WIDTH, RIB_HEIGHT, RIB_HEIGHT), x=INNER_RADIUS - THICKNESS / 2, z=HEIGHT)
s3d.join(block, rib)
s3d.hole(block, HOLE_DIAMETER, depth=HOLE_DEPTH - RIB_HEIGHT, on=s3d.Frame((INNER_RADIUS / 2, 0, HEIGHT + RIB_HEIGHT)))
s3d.chamfer(block, CHAMFER, angle=30)
