import sand3d as s3d

WIDTH = 381
LEFT_HEIGHT = 254
RIGHT_HEIGHT = 381
DEPTH = 19.05

panel = s3d.extrude("ExtrudedProfile", [(-WIDTH / 2, 0), (-WIDTH / 2, LEFT_HEIGHT), (WIDTH / 2, RIGHT_HEIGHT), (WIDTH / 2, 0)], DEPTH)