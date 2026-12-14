import sand3d as s3d

HEIGHT = 33.17
UPPER_WIDTH = 19.3
STEP_HEIGHT = 13.67
TOTAL_WIDTH = 44.83
DEPTH = 25.4

profile = s3d.poly([(0, 0), (0, HEIGHT), (UPPER_WIDTH, HEIGHT), (UPPER_WIDTH, STEP_HEIGHT), (TOTAL_WIDTH, STEP_HEIGHT), (TOTAL_WIDTH, 0)])
part = s3d.extrude("ExtrudedProfile", profile, DEPTH, both=True)
part = s3d.at(part, x=-TOTAL_WIDTH / 2, rx=90)