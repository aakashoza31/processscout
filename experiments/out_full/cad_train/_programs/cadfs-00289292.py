import sand3d as s3d

MAJOR_RADIUS = 30.12
MINOR_RADIUS = 19.17
EXTRUSION_DEPTH = 84.7
FILLET_RADIUS = 5.0

body = s3d.extrude("EllipticalExtrusion", s3d.ellipse(2 * MAJOR_RADIUS, 2 * MINOR_RADIUS), EXTRUSION_DEPTH)
s3d.fillet(body, FILLET_RADIUS, edges="top bottom")