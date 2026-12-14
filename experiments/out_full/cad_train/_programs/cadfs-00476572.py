import sand3d as s3d

WIDTH = 75.35
DEPTH = 25.4
HEIGHT = 62.36
STEP = HEIGHT / 3
PROFILE = [(-WIDTH / 2, 0), (WIDTH / 2, 0), (WIDTH / 2, STEP), (WIDTH / 4, STEP), (WIDTH / 4, STEP * 2), (0, STEP * 2), (0, HEIGHT), (-WIDTH / 2, HEIGHT)]

stair = s3d.extrude("stair", s3d.poly(PROFILE), DEPTH)
stair = s3d.at(stair, rx=90, y=DEPTH / 2)