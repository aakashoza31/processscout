import sand3d as s3d

WIDTH = 80
DEPTH = 60
THICKNESS = 12
ARM = 12
HOLE_D = 5

plate = s3d.extrude("L plate", s3d.poly([(-WIDTH / 2, -DEPTH / 2), (WIDTH / 2, -DEPTH / 2), (WIDTH / 2, DEPTH / 2), (WIDTH / 2 - ARM, DEPTH / 2), (WIDTH / 2 - ARM, -DEPTH / 2 + ARM), (-WIDTH / 2, -DEPTH / 2 + ARM)]), THICKNESS)
s3d.hole(plate, HOLE_D, on=[(-WIDTH / 2, -DEPTH / 2 + ARM / 2), (-15, -DEPTH / 2 + ARM / 2), (10, -DEPTH / 2 + ARM / 2), (WIDTH / 2 - ARM / 2, -10), (WIDTH / 2 - ARM / 2, 8), (WIDTH / 2 - ARM / 2, 26)])