import sand3d as s3d

WIDTH = 80.0
DEPTH = 30.0
THICKNESS = 5.0
GUSSET = 15.0
HOLE_DIAMETER = 3.3
CBORE_DIAMETER = 5.8
CBORE_DEPTH = 4.0
HOLE_SPACING = 20.0
HOLE_COUNT = 3
HOLE_OFFSET = 20.0
CHAMFER = 0.8

plate = s3d.extrude("Plate", s3d.poly([(0, 0), (WIDTH, 0), (WIDTH, DEPTH), (WIDTH + GUSSET, DEPTH), (WIDTH, DEPTH + GUSSET), (0, DEPTH + GUSSET)]), THICKNESS)
plate = s3d.transform(plate, x=-WIDTH / 2, y=-(DEPTH + GUSSET) / 2)
s3d.chamfer(plate, CHAMFER)
s3d.hole(plate, HOLE_DIAMETER, on=s3d.grid(HOLE_COUNT, 1, HOLE_SPACING).move(x=HOLE_OFFSET - WIDTH / 2), cbore=(CBORE_DIAMETER, CBORE_DEPTH))