import sand3d as s3d

WIDTH = 76.2
HEIGHT = 101.6
DEPTH = 25.4
CORNER_RADIUS = 25.4
EDGE_RADIUS = 5.08
HOLE_RADIUS = 14.12

plate = s3d.extrude("RoundedPlate", s3d.rect(WIDTH, HEIGHT, r=CORNER_RADIUS), DEPTH)
s3d.chamfer(plate, EDGE_RADIUS, edges="top bottom", angle=30)
s3d.hole(plate, 2 * HOLE_RADIUS)
