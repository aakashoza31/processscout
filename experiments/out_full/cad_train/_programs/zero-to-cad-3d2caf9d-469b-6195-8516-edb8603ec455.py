import sand3d as s3d
import math
OUTER_RADIUS = 45.0
INNER_RADIUS = 30.0
PLATFORM_THICKNESS = 5.0
DECORATIVE_ARC_RADIUS = 38.0
DECORATIVE_ARC_ANGLE = 60.0
DECORATIVE_ARC_HEIGHT = 2.0
HOLE_DIAMETER = 10.0
COUNTERBORE_DIAMETER = 6.0
COUNTERBORE_DEPTH = 3.0
CHAMFER_DISTANCE = 0.5
ring = s3d.extrude("TurntablePlatform", s3d.circle(OUTER_RADIUS * 2), PLATFORM_THICKNESS)
s3d.hole(ring, INNER_RADIUS * 2)
arc_profile = s3d.poly([s3d.arc(center=(10.99, 0), r=29.01, start=-40.9, end=40.9), (32.91, 19.0), (32.91, -19.0)])
segment = s3d.extrude("DecorativeArc", arc_profile, DECORATIVE_ARC_HEIGHT, on=ring.face("top"))
s3d.join(ring, segment)