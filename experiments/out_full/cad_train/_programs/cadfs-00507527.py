import sand3d as s3d
LENGTH = 320
WIDTH = 50
THICKNESS = 20
LARGE_D = 12
SMALL_D = 3
LARGE_PITCH = 64
SMALL_PITCH = 32
EDGE_ROW = 18
plate = s3d.extrude("plate", s3d.rect(LENGTH, WIDTH), THICKNESS)
s3d.hole(plate, LARGE_D, on=s3d.grid(5, 1, LARGE_PITCH))
s3d.hole(plate, SMALL_D, on=s3d.grid(10, 1, SMALL_PITCH).move(y=EDGE_ROW))
s3d.hole(plate, SMALL_D, on=s3d.grid(10, 1, SMALL_PITCH).move(y=-EDGE_ROW))