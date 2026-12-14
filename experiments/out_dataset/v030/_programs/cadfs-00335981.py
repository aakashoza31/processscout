import sand3d as s3d

WIDTH = 112
HEIGHT = 51
DEPTH = 57
RECESS_LEFT = 19
RECESS_RIGHT = 93
RECESS_FRONT = 16
RECESS_DEPTH = 38
WINDOW_WIDTH = 19
WINDOW_HEIGHT = 19
WINDOW_X = 38
WINDOW_Z = 19
body = s3d.box("Body", WIDTH, HEIGHT, DEPTH)
recess = s3d.at(s3d.box("Rear recess", RECESS_RIGHT - RECESS_LEFT, HEIGHT - RECESS_FRONT, RECESS_DEPTH), x=(RECESS_LEFT + RECESS_RIGHT) / 2 - WIDTH / 2, y=(RECESS_FRONT + HEIGHT) / 2 - HEIGHT / 2, z=DEPTH - RECESS_DEPTH)
s3d.cut(body, recess)
windows = s3d.at(s3d.box("Window", WINDOW_WIDTH, HEIGHT, WINDOW_HEIGHT), x=WINDOW_X + WINDOW_WIDTH / 2 - WIDTH / 2, z=WINDOW_Z)
second_window = s3d.transform(s3d.copy(windows), x=36)
s3d.cut(body, windows, second_window)
round_cut = s3d.at(s3d.cylinder("Circular cut", 16, 16), x=0, y=-HEIGHT / 2 + 8, z=8, rx=90)
s3d.cut(body, round_cut)