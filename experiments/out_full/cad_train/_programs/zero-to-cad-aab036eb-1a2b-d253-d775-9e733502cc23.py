import sand3d as s3d

BASE_X = 80
BASE_Y = 50
BASE_Z = 20
PAD_X = 60
PAD_Y = 32
PAD_Z = 5
HOLE_D = 4
HOLE_X = 60
HOLE_Y = 32
PAD_EDGE_R = 0.25

base = s3d.box("base", BASE_X, BASE_Y, BASE_Z)
pad = s3d.at(s3d.box("raised pad", PAD_X, PAD_Y, PAD_Z), z=BASE_Z)
s3d.fillet(pad, PAD_EDGE_R, edges="top")
s3d.join(base, pad)
s3d.hole(base, HOLE_D, on=s3d.grid(2, 2, HOLE_X, HOLE_Y))