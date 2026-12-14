import sand3d as s3d

OUTER_WIDTH = 495.3
BODY_WIDTH = 444.5
HEIGHT = 154.94
BASE_THICKNESS = 5.08
BODY_DEPTH = 425.45

base = s3d.box("base", OUTER_WIDTH, HEIGHT, BASE_THICKNESS)
body = s3d.box("body", BODY_WIDTH, HEIGHT, BODY_DEPTH)
body = s3d.at(body, z=BASE_THICKNESS)
s3d.join(base, body)