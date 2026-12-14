import sand3d as s3d

LENGTH = 80
DEPTH = 12
HEIGHT = 10
TOOTH_WIDTH = 5
TOOTH_DEPTH = 5
TOOTH_COUNT = 8
PITCH = 10

spine = s3d.box("spine", LENGTH, DEPTH - TOOTH_DEPTH, HEIGHT)
teeth = s3d.at(s3d.box("tooth", TOOTH_WIDTH, TOOTH_DEPTH, HEIGHT), on=s3d.grid(TOOTH_COUNT, 1, PITCH).move(y=(DEPTH - TOOTH_DEPTH) / 2 + TOOTH_DEPTH / 2))
s3d.join(spine, teeth)
