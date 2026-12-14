import sand3d as s3d

WIDTH = 1219.2
HEIGHT = 203.2
DEPTH = 25.4

plate = s3d.extrude("ExtrudedRectangle", s3d.rect(WIDTH, HEIGHT), DEPTH)
