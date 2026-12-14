import sand3d as s3d
LENGTH = 190.5
LEFT_HEIGHT = 57.48
RIGHT_HEIGHT = 38.1
DEPTH = 25.4
shape = s3d.extrude("ExtrudedProfile", s3d.poly([(-LENGTH / 2, 0), (-LENGTH / 2, LEFT_HEIGHT), (LENGTH / 2, RIGHT_HEIGHT), (LENGTH / 2, 0)]), DEPTH, on=s3d.Frame((0, DEPTH / 2, 0), normal=(0, -1, 0), up=(0, 0, 1)))