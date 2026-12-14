import sand3d as s3d

BASE_WIDTH = 80.0
BASE_LENGTH = 80.0
BASE_THICK = 5.0
FRAME_HEIGHT = 8.0
HEX_OUTER_DIA = 70.0
HEX_INNER_DIA = 60.0
CHAMFER_DIST = 1.0
SCREW_HOLE_DIA = 4.0
HOLE_CIRCLE_RADIUS = 30.0

base = s3d.extrude("base", s3d.rect(BASE_WIDTH, BASE_LENGTH, chamfer=CHAMFER_DIST), BASE_THICK)
outer = s3d.at(s3d.extrude("frame outer", s3d.polygon(6, HEX_OUTER_DIA), FRAME_HEIGHT, on=base.face("top")), rz=90)
inner = s3d.at(s3d.extrude("frame inner cutter", s3d.polygon(6, HEX_INNER_DIA), FRAME_HEIGHT + BASE_THICK + FRAME_HEIGHT, on=base.face("top")), rz=90)
s3d.join(base, outer)
s3d.cut(base, inner)
s3d.hole(base, SCREW_HOLE_DIA, on=s3d.ring(8, HOLE_CIRCLE_RADIUS))