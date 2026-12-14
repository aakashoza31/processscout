import sand3d as s3d

LENGTH = 100
WIDTH = 80
THICKNESS = 15
EDGE_BEVEL = 0.5

plate = s3d.box("plate", LENGTH, WIDTH, THICKNESS)
s3d.chamfer(plate, EDGE_BEVEL, edges="all")