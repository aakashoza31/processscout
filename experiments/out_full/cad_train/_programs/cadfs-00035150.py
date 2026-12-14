import sand3d as s3d

WIDTH = 292.1
DEPTH = 127.0
THICKNESS = 3.175

plate = s3d.extrude("ExtrudedRectangle", s3d.rect(WIDTH, DEPTH), THICKNESS)