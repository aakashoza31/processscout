import sand3d as s3d

WIDTH = 50.8
DEPTH = 50.8
HEIGHT = 25.4
WALL = 2.54
CORNER_CHAMFER = 6.35

outer = s3d.extrude("Tray", s3d.poly([(-WIDTH / 2, -DEPTH / 2 + CORNER_CHAMFER), (-WIDTH / 2 + CORNER_CHAMFER, -DEPTH / 2), (WIDTH / 2 - CORNER_CHAMFER, -DEPTH / 2), (WIDTH / 2, -DEPTH / 2 + CORNER_CHAMFER), (WIDTH / 2, DEPTH / 2), (-WIDTH / 2, DEPTH / 2)]), HEIGHT)
cavity = s3d.at(s3d.box("Cavity", WIDTH - 2 * WALL, DEPTH - 2 * WALL, HEIGHT), z=WALL)
s3d.cut(outer, cavity)
