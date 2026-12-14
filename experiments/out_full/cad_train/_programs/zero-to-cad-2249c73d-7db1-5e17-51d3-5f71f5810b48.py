import sand3d as s3d

WIDTH = 70.0
HEIGHT = 80.0
THICK = 8.0
INNER_W = 30.0
INNER_H = 20.0

plate = s3d.box("Rectangular plate", WIDTH, HEIGHT, THICK)
s3d.pocket(plate, s3d.rect(INNER_W, INNER_H), depth=THICK)