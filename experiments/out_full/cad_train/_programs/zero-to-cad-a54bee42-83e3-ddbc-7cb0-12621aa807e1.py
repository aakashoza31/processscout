import sand3d as s3d

WIDTH = 100
DEPTH = 90
THICKNESS = 8
ARM = 20

plate = s3d.extrude("L plate", s3d.poly([(-WIDTH / 2, -DEPTH / 2), (WIDTH / 2, -DEPTH / 2), (WIDTH / 2, DEPTH / 2), (WIDTH / 2 - ARM, DEPTH / 2), (WIDTH / 2 - ARM, -DEPTH / 2 + ARM), (-WIDTH / 2, -DEPTH / 2 + ARM)]), THICKNESS)