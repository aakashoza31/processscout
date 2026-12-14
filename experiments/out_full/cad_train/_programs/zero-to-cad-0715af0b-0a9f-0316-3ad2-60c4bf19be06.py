import sand3d as s3d

BASE_LENGTH = 80.0
BASE_WIDTH = 70.0
BASE_THICKNESS = 5.0
HEX_OUTER_DIA = 50.0
HEX_INNER_DIA = 44.0
HEX_FRAME_HEIGHT = 8.0
RIB_WIDTH = 10.0
RIB_LENGTH = 40.0
RIB_HEIGHT = 8.0
COUNTERSINK_DIAMETER = 4.0
COUNTERSINK_HEAD_DIA = 8.0
COUNTERSINK_ANGLE = 82.0
CHAMFER_SIZE = 0.5

base = s3d.box("base", BASE_LENGTH, BASE_WIDTH, BASE_THICKNESS)
outer = s3d.at(s3d.extrude("hex frame", s3d.polygon(6, HEX_OUTER_DIA), HEX_FRAME_HEIGHT), z=BASE_THICKNESS)
s3d.join(base, outer)
inner = s3d.at(s3d.extrude("hex opening", s3d.polygon(6, HEX_INNER_DIA), HEX_FRAME_HEIGHT), z=BASE_THICKNESS)
s3d.cut(base, inner)
s3d.chamfer(base, CHAMFER_SIZE, edges="side")
rib = s3d.at(s3d.box("rib", RIB_LENGTH, RIB_WIDTH, RIB_HEIGHT), z=BASE_THICKNESS + HEX_FRAME_HEIGHT)
s3d.join(base, rib)
holes = [(BASE_LENGTH / 2 - 15, BASE_WIDTH / 2 - 10), (BASE_LENGTH / 2 - 15, -BASE_WIDTH / 2 + 10), (-BASE_LENGTH / 2 + 15, BASE_WIDTH / 2 - 10), (-BASE_LENGTH / 2 + 15, -BASE_WIDTH / 2 + 10), (0, BASE_WIDTH / 2 - 12), (0, -BASE_WIDTH / 2 + 12), (BASE_LENGTH / 2 - 12, 0), (-BASE_LENGTH / 2 + 12, 0)]
s3d.hole(base, COUNTERSINK_DIAMETER, on=holes)