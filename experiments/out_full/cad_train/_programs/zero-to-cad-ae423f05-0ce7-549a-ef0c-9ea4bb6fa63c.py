import sand3d as s3d

LENGTH = 80
DEPTH = 40
HEIGHT = 20
SHAFT_END = 20
SHAFT_WIDTH = 20
BEVEL = 1

outline = s3d.poly([(-LENGTH / 2, -SHAFT_WIDTH / 2), (SHAFT_END, -SHAFT_WIDTH / 2), (SHAFT_END, -DEPTH / 2), (LENGTH / 2, -DEPTH / 2), (LENGTH / 2, DEPTH / 2), (SHAFT_END, DEPTH / 2), (SHAFT_END, SHAFT_WIDTH / 2), (-LENGTH / 2, SHAFT_WIDTH / 2)])
part = s3d.extrude("T bar", outline, HEIGHT)
s3d.chamfer(part, BEVEL)