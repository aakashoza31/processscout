import sand3d as s3d

WIDTH = 12.0
DEPTH = 10.0
HEIGHT = 12.0
TAPER_DEPTH = 2.0
TAPER_WIDTH = 3.0

profile = s3d.poly([(-WIDTH / 2, -DEPTH / 2), (WIDTH / 2, -DEPTH / 2), (WIDTH / 2, DEPTH / 2 - TAPER_DEPTH), (WIDTH / 2 - TAPER_WIDTH, DEPTH / 2), (-WIDTH / 2 + TAPER_WIDTH, DEPTH / 2), (-WIDTH / 2, DEPTH / 2 - TAPER_DEPTH)])
part = s3d.extrude("ExtrudedProfile", profile, HEIGHT)