import sand3d as s3d
LENGTH = 110
WIDTH = 120
HEIGHT = 72
BASE_Z = 25
UPPER_BEVEL = 26.21
END_BEVEL = 26.21
LOW_END_HEIGHT = 28.26

profile = s3d.poly([(-LENGTH / 2, 0), (LENGTH / 2, 0), (LENGTH / 2 - UPPER_BEVEL, HEIGHT), (-LENGTH / 2 + END_BEVEL, HEIGHT)])
block = s3d.extrude("ParametricBlock", profile, WIDTH, both=True, on=s3d.Frame((-LENGTH / 2, 0, 0), normal=(0, -1, 0), up=(0, 0, 1)))