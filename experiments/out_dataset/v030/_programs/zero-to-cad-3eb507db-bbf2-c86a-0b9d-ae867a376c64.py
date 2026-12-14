import sand3d as s3d

WIDTH = 70.0
HEIGHT = 60.0
THICKNESS = 6.0
GUSSET = 15.0
CHAMFER = 1.0
HOLE_X = 45.0
HOLE_Y = 30.0
HOLE_DIAMETER = 5.0

plate = s3d.extrude("Plate", s3d.poly([(0, 0), (WIDTH, 0), (WIDTH, HEIGHT - GUSSET), (WIDTH - GUSSET, HEIGHT), (0, HEIGHT)]), THICKNESS)
plate = s3d.at(plate, x=-WIDTH / 2, y=-HEIGHT / 2)
s3d.chamfer(plate, CHAMFER)
s3d.hole(plate, HOLE_DIAMETER, on=(HOLE_X - WIDTH / 2, HOLE_Y - HEIGHT / 2))
s3d.chamfer(plate, 0.5, edges="bottom")