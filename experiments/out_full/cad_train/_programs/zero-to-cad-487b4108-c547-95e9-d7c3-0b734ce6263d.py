import sand3d as s3d

OUTER_DIA = 30.0
INNER_DIA = 12.0
LENGTH = 30.0
FILLET_RADIUS = 0.6
MOUNTING_HOLE_DIA = 4.0
MOUNTING_HOLE_COUNT = 4
MOUNTING_HOLE_CIRCLE_DIA = 20.0
SET_SCREW_DIA = 3.0
SET_SCREW_HEAD_DIA = 7.0
SET_SCREW_HEAD_DEPTH = 2.0
KNURL_DEPTH = 1.0
KNURL_WIDTH = 0.8
KNURL_PITCH = 10.0
RIB_WIDTH = 5.0
RIB_HEIGHT = 2.0
RIB_LENGTH = 15.0
WALL_THICKNESS = (OUTER_DIA - INNER_DIA) / 2
CUTTER_EXTRA = FILLET_RADIUS
KNURL_CUT_DEPTH = KNURL_DEPTH + CUTTER_EXTRA
SIDE_CUTTER_LENGTH = WALL_THICKNESS + CUTTER_EXTRA
KNURL_COUNT = int(360 / KNURL_PITCH)

collar = s3d.tube("collar", OUTER_DIA, INNER_DIA, LENGTH)
s3d.soften(collar, FILLET_RADIUS)
s3d.hole(collar, MOUNTING_HOLE_DIA, on=s3d.ring(MOUNTING_HOLE_COUNT, MOUNTING_HOLE_CIRCLE_DIA / 2))
side_frame = s3d.Frame((0, OUTER_DIA / 2 - WALL_THICKNESS / 2, LENGTH / 2), normal=(1, 0, 0))
screw_hole = s3d.at(s3d.cylinder("set screw hole", SET_SCREW_DIA, SIDE_CUTTER_LENGTH), on=side_frame)
s3d.cut(collar, screw_hole)
head_start_x = WALL_THICKNESS - SET_SCREW_HEAD_DEPTH
head_frame = s3d.Frame((head_start_x + (SET_SCREW_HEAD_DEPTH + CUTTER_EXTRA) / 2, OUTER_DIA / 2 - WALL_THICKNESS / 2, LENGTH / 2), normal=(1, 0, 0))
head = s3d.at(s3d.cylinder("set screw head", SET_SCREW_HEAD_DIA, SET_SCREW_HEAD_DEPTH + CUTTER_EXTRA), on=head_frame)
s3d.cut(collar, head)
rib = s3d.box("rib", RIB_WIDTH, RIB_HEIGHT, RIB_LENGTH)
rib = s3d.at(rib, x=OUTER_DIA / 2 + RIB_WIDTH / 4, z=-RIB_LENGTH / 2)
s3d.join(collar, rib)
knurl_tool = s3d.box("knurl cutter", KNURL_CUT_DEPTH, KNURL_WIDTH, LENGTH)
knurl_tool = s3d.at(knurl_tool, z=0)
s3d.cut(collar, s3d.at(knurl_tool, on=s3d.ring(KNURL_COUNT, INNER_DIA / 2 - KNURL_CUT_DEPTH / 2)))