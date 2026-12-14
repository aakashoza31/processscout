import sand3d as s3d

LENGTH = 60.33
WIDTH = 31.75
BASE_HEIGHT = 6.35
STEP_INSET = 14.29
RAISED_WIDTH = LENGTH - 2 * STEP_INSET

profile = [(-LENGTH / 2, 0), (LENGTH / 2, 0), (LENGTH / 2, BASE_HEIGHT), (RAISED_WIDTH / 2, BASE_HEIGHT), (RAISED_WIDTH / 2, 2 * BASE_HEIGHT), (-RAISED_WIDTH / 2, 2 * BASE_HEIGHT), (-RAISED_WIDTH / 2, BASE_HEIGHT), (-LENGTH / 2, BASE_HEIGHT)]
block = s3d.extrude("Stepped Block", s3d.poly(profile), WIDTH)
s3d.at(block, y=0, z=0, rx=90)
s3d.at(block, z=0)