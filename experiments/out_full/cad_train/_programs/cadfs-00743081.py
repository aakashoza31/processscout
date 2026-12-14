import sand3d as s3d

WIDTH = 50.8
LENGTH = 38.1
BASE_HEIGHT = 25.4
CUT_DEPTH = 12.7

body = s3d.box("Body", WIDTH, LENGTH, BASE_HEIGHT)
channel = [(-WIDTH / 2, -LENGTH / 2 + 12.7), (-WIDTH / 2 + 31.75, -LENGTH / 2), (WIDTH / 2, -LENGTH / 2), (WIDTH / 2, -LENGTH / 2 + 19.05), (-WIDTH / 2, -LENGTH / 2 + 31.75)]
tool = s3d.at(s3d.extrude("Channel", s3d.poly(channel), CUT_DEPTH), z=BASE_HEIGHT - CUT_DEPTH)
s3d.cut(body, tool)