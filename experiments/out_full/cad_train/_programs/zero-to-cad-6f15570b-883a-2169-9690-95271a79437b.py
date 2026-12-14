import sand3d as s3d

BASE_LENGTH = 80.0
BASE_WIDTH = 80.0
BASE_THICKNESS = 6.0
HEX_OUTER_RADIUS = 30.0
FRAME_THICKNESS = 4.0
HEX_INNER_RADIUS = HEX_OUTER_RADIUS - FRAME_THICKNESS
FRAME_HEIGHT = 8.0

base = s3d.box("base", BASE_LENGTH, BASE_WIDTH, BASE_THICKNESS)
outer_frame = s3d.extrude("outer_frame", s3d.polygon(6, HEX_OUTER_RADIUS), FRAME_HEIGHT, on=s3d.Frame((0, 0, BASE_THICKNESS)))
s3d.join(base, outer_frame)
s3d.cut(base, s3d.extrude("inner_opening", s3d.polygon(6, HEX_INNER_RADIUS), FRAME_HEIGHT + BASE_THICKNESS, on=s3d.Frame((0, 0, BASE_THICKNESS))))