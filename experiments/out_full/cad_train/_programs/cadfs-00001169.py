import sand3d as s3d

LENGTH = 450
WIDTH = 105
DEPTH = 18

s3d.extrude("ExtrudedRectangle", s3d.rect(LENGTH, WIDTH), DEPTH)