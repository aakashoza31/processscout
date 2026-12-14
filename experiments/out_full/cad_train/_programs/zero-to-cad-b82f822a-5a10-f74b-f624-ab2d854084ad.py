import sand3d as s3d

LENGTH = 80
DEPTH = 40
HEIGHT = 12
THICKNESS = 10
NOTCH_WIDTH = 6
NOTCH_DEPTH = 6
BEVEL = 2

outline = s3d.poly([(-LENGTH / 2, -DEPTH / 2), (LENGTH / 2, -DEPTH / 2), (LENGTH / 2, -DEPTH / 2 + THICKNESS), (-LENGTH / 2 + THICKNESS, -DEPTH / 2 + THICKNESS), (-LENGTH / 2 + THICKNESS, DEPTH / 2), (-LENGTH / 2, DEPTH / 2)])
bar = s3d.extrude("bar", outline, HEIGHT)
s3d.pocket(bar, s3d.rect(NOTCH_WIDTH, THICKNESS), depth=NOTCH_DEPTH, on=bar.face("top").move(y=-DEPTH / 2 + THICKNESS / 2))
s3d.chamfer(bar, BEVEL, edges="all")