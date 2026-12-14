import sand3d as s3d

BASE_LENGTH = 80.0
BASE_WIDTH = 60.0
BASE_THICKNESS = 5.0
FRAME_HEIGHT = 8.0
HEX_OUTER_DIA = 58.0
HEX_INNER_DIA = 34.0
POCKET_LENGTH = 30.0
POCKET_WIDTH = 20.0
POCKET_DEPTH = 3.0
HOLE_DIAMETER = 4.0
HOLE_CIRCLE_RADIUS = (HEX_INNER_DIA + HEX_OUTER_DIA) / 4.0
CHAMFER_DISTANCE = 0.5

base = s3d.extrude("Part", s3d.rect(BASE_LENGTH, BASE_WIDTH, chamfer=CHAMFER_DISTANCE), BASE_THICKNESS)
outer = s3d.at(s3d.extrude("OuterFrame", s3d.polygon(6, HEX_OUTER_DIA), FRAME_HEIGHT), z=BASE_THICKNESS)
s3d.join(base, outer)
inner = s3d.at(s3d.extrude("InnerCutter", s3d.polygon(6, HEX_INNER_DIA), FRAME_HEIGHT), z=BASE_THICKNESS)
s3d.cut(base, inner)
s3d.hole(base, HOLE_DIAMETER, on=s3d.ring(6, HOLE_CIRCLE_RADIUS))
