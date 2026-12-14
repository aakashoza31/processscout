import sand3d as s3d

BASE_WIDTH = 10
BASE_DEPTH = 10
BASE_HEIGHT = 2
TOWER_WIDTH = 2
TOWER_DEPTH = 2
TOWER_HEIGHT = 2

base = s3d.box("base", BASE_WIDTH, BASE_DEPTH, BASE_HEIGHT)
tower = s3d.at(s3d.box("tower", TOWER_WIDTH, TOWER_DEPTH, TOWER_HEIGHT), z=BASE_HEIGHT)
s3d.join(base, tower)