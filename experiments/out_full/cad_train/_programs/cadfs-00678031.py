import sand3d as s3d

PROFILE_DIAMETER = 7.62
EXTRUSION_DEPTH = 149.225
FILLET_RADIUS = 1.27

part = s3d.extrude("FilletedExtrusion", s3d.circle(PROFILE_DIAMETER), EXTRUSION_DEPTH)
s3d.fillet(part, FILLET_RADIUS, edges="top bottom")