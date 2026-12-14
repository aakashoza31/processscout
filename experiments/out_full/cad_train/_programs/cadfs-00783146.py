import sand3d as s3d

BODY_LENGTH = 120.0
BODY_HEIGHT = 25.0
BODY_DEPTH = 50.0
NOTCH_RADIUS = 18.0

block = s3d.extrude("notched_block", s3d.poly([(-BODY_LENGTH / 2, 0), (-NOTCH_RADIUS, 0), s3d.arc(center=(0, 0), r=NOTCH_RADIUS, start=180, end=0), (BODY_LENGTH / 2, 0), (BODY_LENGTH / 2, BODY_HEIGHT), (-BODY_LENGTH / 2, BODY_HEIGHT)]), BODY_DEPTH, on=s3d.Frame((0, BODY_DEPTH / 2, 0), normal=(0, -1, 0), up=(0, 0, 1)))