import sand3d as s3d

MAJOR_RADIUS = 584.2
MINOR_RADIUS = 292.1
EXTRUSION_DEPTH = 101.6
FILLET_RADIUS = 25.4

solid = s3d.extrude("EllipticalSolid", s3d.ellipse(2 * MAJOR_RADIUS, 2 * MINOR_RADIUS), EXTRUSION_DEPTH)
s3d.fillet(solid, FILLET_RADIUS, edges="top")