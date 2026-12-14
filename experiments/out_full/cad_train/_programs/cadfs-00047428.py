import sand3d as s3d

LENGTH = 282
WIDTH = 122
THICKNESS = 3
PITCH = 31
HOLE_D = 6
SMALL_D = 2
EDGE_X = 4
EDGE_Y = 5

plate = s3d.box("perforated sheet", LENGTH, WIDTH, THICKNESS)
s3d.hole(plate, HOLE_D, on=s3d.grid(9, 1, PITCH).move(y=-4))
s3d.hole(plate, SMALL_D, on=s3d.grid(9, 1, PITCH).move(x=-12, y=-4))
s3d.hole(plate, SMALL_D, on=s3d.grid(9, 1, PITCH).move(x=12, y=-4))
s3d.hole(plate, SMALL_D, on=s3d.grid(18, 1, PITCH / 2).move(y=-WIDTH / 2 + EDGE_Y))
s3d.hole(plate, SMALL_D, on=s3d.grid(18, 1, PITCH / 2).move(y=WIDTH / 2 - EDGE_Y))