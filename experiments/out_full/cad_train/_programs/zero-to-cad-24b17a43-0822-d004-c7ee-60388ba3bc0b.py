import sand3d as s3d
LENGTH_X = 10
WIDTH_Y = 10
HEIGHT_Z = 10
CHAMFER_SIZE = 1

shape = s3d.extrude("ChamferedBox", s3d.rect(WIDTH_Y, HEIGHT_Z, chamfer=CHAMFER_SIZE), LENGTH_X, both=True)
shape = s3d.at(shape, ry=90, z=LENGTH_X / 2)
