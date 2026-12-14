import sand3d as s3d

WIDTH = 101.6
HEIGHT = 203.2
THICKNESS = 2.5

plate = s3d.extrude("Plate", s3d.rect(WIDTH, HEIGHT), THICKNESS)