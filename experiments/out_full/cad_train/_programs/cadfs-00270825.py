import sand3d as s3d

BASE_WIDTH = 50.8
BASE_DEPTH = 50.8
BASE_HEIGHT = 50.8
UPPER_WIDTH = 25.4
UPPER_DEPTH = 25.4
UPPER_HEIGHT = 25.4
BOSS_RADIUS = 12.7
BOSS_LENGTH = 25.4
BORE_RADIUS = 12.7
BORE_DEPTH = 12.7

body = s3d.box("body", BASE_WIDTH, BASE_DEPTH, BASE_HEIGHT)
upper = s3d.at(s3d.box("upper", UPPER_WIDTH, UPPER_DEPTH, UPPER_HEIGHT), z=BASE_HEIGHT)
s3d.join(body, upper)
boss = s3d.at(s3d.cylinder("boss", BOSS_RADIUS * 2, BOSS_LENGTH), x=BASE_WIDTH / 2, z=BASE_HEIGHT / 2, ry=90)
s3d.join(body, boss)
s3d.hole(body, BORE_RADIUS * 2, depth=BORE_DEPTH, on=s3d.Frame((0, BASE_DEPTH / 2, BASE_HEIGHT / 2), normal=(0, 1, 0), up=(0, 0, 1)))