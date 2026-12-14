import sand3d as s3d

WIDTH = 80
DEPTH = 70
THICKNESS = 8
CORNER = 1
EDGE_X = WIDTH / 2
LARGE_HOLE_D = 16
HOLE_D = 5
COUNTERBORE_D = 9
COUNTERBORE_DEPTH = 3
HOLE_SPACING = 12
BEVEL = 0.8

plate = s3d.extrude("plate", s3d.rect(WIDTH, DEPTH, r=CORNER), THICKNESS)
s3d.hole(plate, LARGE_HOLE_D, on=(EDGE_X, 0))
s3d.hole(plate, HOLE_D, cbore=(COUNTERBORE_D, COUNTERBORE_DEPTH), on=[(EDGE_X, -HOLE_SPACING), (EDGE_X, HOLE_SPACING)])
s3d.chamfer(plate, BEVEL, edges="top bottom")