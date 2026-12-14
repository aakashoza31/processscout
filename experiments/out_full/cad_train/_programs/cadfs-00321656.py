import sand3d as s3d

OUTER_RADIUS = 47.54
EXTRUSION_DEPTH = 93.9
HOLE_DIAMETER = 6.35

body = s3d.cylinder("ExtrudedBody", OUTER_RADIUS * 2, EXTRUSION_DEPTH)
s3d.hole(body, HOLE_DIAMETER)
