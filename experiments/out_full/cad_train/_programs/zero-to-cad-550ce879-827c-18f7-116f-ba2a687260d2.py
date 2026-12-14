import sand3d as s3d

WIDTH = 82
DEPTH = 80
THICKNESS = 12
BAR = 12

part = s3d.extrude("part", s3d.poly([(-WIDTH / 2, -DEPTH / 2), (-WIDTH / 2, DEPTH / 2), (-WIDTH / 2 + BAR, DEPTH / 2), (-WIDTH / 2 + BAR, BAR / 2), (WIDTH / 2, BAR / 2), (WIDTH / 2, -BAR / 2), (-WIDTH / 2 + BAR, -BAR / 2), (-WIDTH / 2 + BAR, -DEPTH / 2)] , chamfer=2), THICKNESS)