import sand3d as s3d

WIDTH = 50.8
HEIGHT = 50.8
DEPTH = 50.8
HALF_WIDTH = WIDTH / 2
QUARTER_HEIGHT = HEIGHT / 2
ARC_START = (-HALF_WIDTH, HEIGHT)
ARC_MID = (-16.71, 34.09)
ARC_END = (0.0, QUARTER_HEIGHT)

profile = s3d.poly([(0.0, 0.0), (-WIDTH, 0.0), (-WIDTH, HEIGHT), ARC_START, s3d.arc(through=ARC_MID, to=ARC_END)])
part = s3d.extrude("ExtrudedProfile", profile, DEPTH)
s3d.at(part, x=HALF_WIDTH, y=0)