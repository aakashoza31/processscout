import sand3d as s3d

LENGTH = 127.0
RADIUS = 3.175
HALF_WIDTH = 1.5875
ARC_END_HEIGHT = 2.75
TOP_HEIGHT = 4.7752
CUT_BOTTOM = 2.7432
CUT_DEPTH = 3.175
NOTCH_LENGTH = 15.875

profile = s3d.poly([(-HALF_WIDTH, TOP_HEIGHT), (HALF_WIDTH, TOP_HEIGHT), (HALF_WIDTH, ARC_END_HEIGHT), s3d.arc(center=(0, 0), r=RADIUS, start=60, end=-240)])
rod = s3d.extrude("ParametricRod", profile, LENGTH, both=True, on=s3d.Frame(normal=(1, 0, 0), up=(0, 0, 1)))
notches = s3d.at(s3d.box("Notch", NOTCH_LENGTH, 2 * RADIUS + 2.0, TOP_HEIGHT + RADIUS - CUT_BOTTOM), on=[s3d.Frame((-55.5625, 0, CUT_BOTTOM)), s3d.Frame((1.5875, 0, CUT_BOTTOM))])
s3d.cut(rod, notches)