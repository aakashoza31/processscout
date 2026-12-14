import sand3d as s3d

BASE_LENGTH = 30
BASE_WIDTH = 30
BASE_HEIGHT = 5
RADIUS = 5
EXTRUSION_HEIGHT = 10

base = s3d.box("base", BASE_LENGTH, BASE_WIDTH, BASE_HEIGHT)
boss = s3d.at(s3d.cylinder("boss", RADIUS * 2, EXTRUSION_HEIGHT), z=BASE_HEIGHT)
s3d.join(base, boss)