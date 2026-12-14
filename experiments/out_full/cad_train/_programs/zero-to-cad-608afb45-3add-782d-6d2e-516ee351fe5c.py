import sand3d as s3d

WIDTH = 80
DEPTH = 50
HEIGHT = 38
THICKNESS = 2
BASE = s3d.extrude("base", s3d.rect(WIDTH, DEPTH), THICKNESS)
BACK = s3d.at(s3d.box("back", WIDTH, THICKNESS, HEIGHT - THICKNESS), y=DEPTH / 2 - THICKNESS / 2, z=THICKNESS)
s3d.join(BASE, BACK)