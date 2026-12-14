import sand3d as s3d

WIDTH = 80
DEPTH = 55
THICKNESS = 10
EDGE_BEVEL = 0.7

plate = s3d.extrude("plate", s3d.rect(WIDTH, DEPTH), THICKNESS)
s3d.chamfer(plate, EDGE_BEVEL, edges="top bottom")