import sand3d as s3d

WIDTH = 80
DEPTH = 110
STEP_X = 50
STEP_Y = 40
THICKNESS = 8

part = s3d.extrude("ExtrudedPolygon", s3d.poly([(-WIDTH / 2, -DEPTH / 2), (WIDTH / 2, -DEPTH / 2), (WIDTH / 2, -DEPTH / 2 + STEP_Y), (STEP_X - WIDTH / 2, -DEPTH / 2 + STEP_Y), (STEP_X - WIDTH / 2, DEPTH / 2), (-WIDTH / 2, DEPTH / 2)]), THICKNESS)