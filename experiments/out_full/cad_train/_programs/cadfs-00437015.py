import sand3d as s3d

WIDTH = 600
BOTTOM_WIDTH = 550
HEIGHT = 830
NOTCH_HEIGHT = 80
EXTRUSION_DEPTH = 600

profile = s3d.poly([(0, HEIGHT), (-WIDTH, HEIGHT), (-WIDTH, NOTCH_HEIGHT), (-BOTTOM_WIDTH, NOTCH_HEIGHT), (-BOTTOM_WIDTH, 0), (0, 0)])
part = s3d.extrude("ExtrudedProfile", profile, EXTRUSION_DEPTH)
s3d.at(part, x=WIDTH / 2, y=-HEIGHT / 2)
