import sand3d as s3d

WIDTH = 91440
HEIGHT = 60960
THICKNESS = 6.35

plate = s3d.extrude("ExtrudedRectangle", s3d.rect(WIDTH, HEIGHT), THICKNESS)
