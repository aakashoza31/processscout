import sand3d as s3d
LENGTH = 27.6
WIDTH = 20.0
HEIGHT = 5.0
RAMP_START = 17.6
body = s3d.extrude("ParametricRamp", s3d.poly([(0, 0), (LENGTH, 0), (RAMP_START, HEIGHT), (0, HEIGHT)]), WIDTH, both=True, on=s3d.Frame((0, 0, 0), normal=(0, -1, 0), up=(0, 0, 1)))