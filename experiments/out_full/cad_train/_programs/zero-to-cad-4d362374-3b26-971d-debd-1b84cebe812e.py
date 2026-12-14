import sand3d as s3d

LENGTH = 70
DEPTH = 50
WIDTH = 10
HEIGHT = 20

profile = s3d.poly([(-LENGTH / 2, -DEPTH / 2), (LENGTH / 2, -DEPTH / 2), (LENGTH / 2, DEPTH / 2), (LENGTH / 2 - WIDTH, DEPTH / 2), (LENGTH / 2 - WIDTH, -DEPTH / 2 + WIDTH), (-LENGTH / 2, -DEPTH / 2 + WIDTH)], chamfer=1)
part = s3d.extrude("bent_bar", profile, HEIGHT)