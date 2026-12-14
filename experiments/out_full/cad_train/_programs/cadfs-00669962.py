import sand3d as s3d

EXTRUSION_OFFSET = 25
EXTRUSION_DEPTH = 25
FILLET_RADIUS = 5

# PROFILE lists the measured vertices of the source outline, rounded to 0.01 mm.
PROFILE = [(47.58, -27.77), (18.60, -51.85), (-19.09, -51.68), (-47.84, -27.32), (-54.20, 9.82), (-35.21, 42.37), (0.26, 55.09), (35.61, 42.03), (54.30, 9.31)]

part = s3d.extrude("ExtrudedProfile", s3d.poly(PROFILE), EXTRUSION_DEPTH)
s3d.at(part, x=-0.0454, y=-1.62, z=0)
s3d.fillet(part, FILLET_RADIUS, edges="top")