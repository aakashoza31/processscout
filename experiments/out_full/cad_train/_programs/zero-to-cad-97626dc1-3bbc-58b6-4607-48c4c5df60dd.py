import sand3d as s3d

WIDTH = 100
DEPTH = 100
THICKNESS = 8
HOLE_D = 8
EDGE_OFFSET = 8

plate = s3d.box("plate", WIDTH, DEPTH, THICKNESS)
s3d.hole(plate, HOLE_D, on=s3d.grid(2, 2, WIDTH - 2 * EDGE_OFFSET, DEPTH - 2 * EDGE_OFFSET))