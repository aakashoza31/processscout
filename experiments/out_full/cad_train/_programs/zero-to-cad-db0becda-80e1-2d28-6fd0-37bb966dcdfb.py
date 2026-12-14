import sand3d as s3d

WIDTH = 80
DEPTH = 80
THICKNESS = 10
LEG = 30
CORNER = 5

plate = s3d.extrude("plate", s3d.poly([(-WIDTH / 2, -DEPTH / 2), (WIDTH / 2, -DEPTH / 2), (WIDTH / 2, -DEPTH / 2 + LEG), (-WIDTH / 2 + LEG, -DEPTH / 2 + LEG), (-WIDTH / 2 + LEG, DEPTH / 2), (-WIDTH / 2, DEPTH / 2)], fillet=CORNER), THICKNESS)