import sand3d as s3d

DIAMETER = 25.4
EXTRUSION_DEPTH = 311.15
EXTRUSION_OFFSET = 25.4
FILLET_RADIUS = 6.35

part = s3d.at(s3d.cylinder("FilletedExtrusion", DIAMETER, EXTRUSION_DEPTH), z=EXTRUSION_OFFSET)
s3d.fillet(part, FILLET_RADIUS, edges="top bottom")