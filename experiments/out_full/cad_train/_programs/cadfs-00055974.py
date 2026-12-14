import sand3d as s3d

OUTER_DIAMETER = 101.6
INNER_DIAMETER = 2.54
EXTRUSION_DEPTH = 25.4

part = s3d.extrude("ExtrudedConcentricCircles", s3d.circle(OUTER_DIAMETER), EXTRUSION_DEPTH)
s3d.hole(part, INNER_DIAMETER)
