import sand3d as s3d

HEIGHT = 835.66
LOWER_LEVEL = 581.66
LEFT_STEP_X = 457.2
RIGHT_STEP_X = 802.64
WIDTH = 1259.84
OFFSET = 25.4
DEPTH = 45.72

panel = s3d.extrude("ExtrudedProfile", s3d.poly([(-WIDTH / 2, 0), (-WIDTH / 2, HEIGHT), (LEFT_STEP_X - WIDTH / 2, HEIGHT), (LEFT_STEP_X - WIDTH / 2, LOWER_LEVEL), (RIGHT_STEP_X - WIDTH / 2, LOWER_LEVEL), (RIGHT_STEP_X - WIDTH / 2, HEIGHT), (WIDTH / 2, HEIGHT), (WIDTH / 2, 0)]), DEPTH)
panel = s3d.at(panel, rx=90, y=DEPTH / 2)