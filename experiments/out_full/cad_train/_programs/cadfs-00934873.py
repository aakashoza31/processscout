import sand3d as s3d
OUTER_RADIUS = 35.5
PART_HEIGHT = 80.0
EXTRUSION_OFFSET = 25.0
HOLE_DIAMETER = 6.0
OUTER_EDGE_FILLET = 2.5
body = s3d.cylinder("ParametricBody", 2 * OUTER_RADIUS, PART_HEIGHT)
s3d.fillet(body, OUTER_EDGE_FILLET, edges="top bottom")
s3d.hole(body, HOLE_DIAMETER)
