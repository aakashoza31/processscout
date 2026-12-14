import sand3d as s3d

WIDTH = 81.28
DEPTH = 25.4
HEIGHT = 55
STEP = WIDTH / 5
RISE = HEIGHT / 5

stair = s3d.extrude("stair", s3d.poly([(0, 0), (WIDTH, 0), (WIDTH, RISE), (4 * STEP, RISE), (4 * STEP, 2 * RISE), (3 * STEP, 2 * RISE), (3 * STEP, 3 * RISE), (2 * STEP, 3 * RISE), (2 * STEP, 4 * RISE), (STEP, 4 * RISE), (STEP, HEIGHT), (0, HEIGHT)]), DEPTH, both=True)
s3d.transform(stair, rx=90, mirror="x")