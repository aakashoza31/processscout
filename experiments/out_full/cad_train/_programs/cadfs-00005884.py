import sand3d as s3d

WIDTH = 139.67
HEIGHT = 25.11
DEPTH = 25.4

part = s3d.extrude("ExtrudedRectangle", s3d.rect(WIDTH, HEIGHT), DEPTH)