import sand3d as s3d
import math

CAP_HEIGHT = 30.0
OUTER_DIA_BOTTOM = 80.0
OUTER_DIA_TOP = 70.0
INNER_DIA_BOTTOM = 50.0
INNER_DIA_TOP = 45.0
VENT_HOLE_DIA = 5.0
VENT_HOLE_COUNT = 12
FILLET_RADIUS = 1.0

outer_taper = math.degrees(math.atan((OUTER_DIA_BOTTOM - OUTER_DIA_TOP) / (2 * CAP_HEIGHT)))
inner_taper = math.degrees(math.atan((INNER_DIA_BOTTOM - INNER_DIA_TOP) / (2 * CAP_HEIGHT)))
body = s3d.extrude("Vented cap", s3d.circle(OUTER_DIA_BOTTOM), CAP_HEIGHT, taper=outer_taper)
cavity = s3d.extrude("cavity", s3d.circle(INNER_DIA_BOTTOM), CAP_HEIGHT + 0.06, taper=inner_taper)
cavity = s3d.at(cavity, z=-0.03)
s3d.cut(body, cavity)
vent_radius = (OUTER_DIA_BOTTOM + INNER_DIA_BOTTOM) / 4
vent_depth = ((OUTER_DIA_BOTTOM - INNER_DIA_BOTTOM) / 2 + (OUTER_DIA_TOP - INNER_DIA_TOP) / 2) / 2
vent_frames = s3d.ring(VENT_HOLE_COUNT, vent_radius, angle=360)
vent_frames = vent_frames.move(z=CAP_HEIGHT)
s3d.hole(body, VENT_HOLE_DIA, depth=vent_depth, on=vent_frames)