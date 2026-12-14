import sand3d as s3d
import math

BASE_RADIUS = 5.0
EXTRUSION_DEPTH = 15.0
DRAFT_ANGLE = 17.1
START_FILLET_RADIUS = 1.0
FAR_FILLET_RADIUS = 2.0
HOLE_RADIUS = 1.5
HOLE_DEPTH = 2.5

FAR_RADIUS = BASE_RADIUS + EXTRUSION_DEPTH * math.tan(math.radians(DRAFT_ANGLE))
body = s3d.extrude("Drafted extrusion", s3d.circle(2 * BASE_RADIUS), EXTRUSION_DEPTH, taper=-DRAFT_ANGLE)
s3d.fillet(body, START_FILLET_RADIUS, edges="bottom")
s3d.fillet(body, FAR_FILLET_RADIUS, edges="top")
s3d.hole(body, 2 * HOLE_RADIUS, depth=HOLE_DEPTH, on=body.face("bottom"))