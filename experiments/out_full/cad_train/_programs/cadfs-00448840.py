import sand3d as s3d

WIDTH = 58.0
DEPTH = 52.0
HEIGHT = 50.0
EDGE_RADIUS = 2.54

body = s3d.box("ParametricSolid", WIDTH, DEPTH, HEIGHT)
s3d.fillet(body, EDGE_RADIUS, edges="all")