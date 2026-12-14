import sand3d as s3d

BASE_LENGTH = 80.0
BASE_WIDTH = 60.0
BASE_THICKNESS = 6.0
CHAMFER_EDGE = 1.0
FRAME_OUTER_DIAMETER = 50.0
FRAME_INNER_DIAMETER = 40.0
FRAME_HEIGHT = 8.0
FRAME_CHAMFER = 0.7
RIB_LENGTH = 30.0
RIB_WIDTH = 10.0
RIB_THICKNESS = 2.0
SCREW_HOLE_DIAMETER = 3.2
HOLE_SPACING_X = 30.0
HOLE_SPACING_Y = 20.0

base = s3d.extrude("base", s3d.rect(BASE_LENGTH, BASE_WIDTH, chamfer=CHAMFER_EDGE), BASE_THICKNESS)
rib = s3d.at(s3d.extrude("rib", s3d.rect(RIB_LENGTH, RIB_WIDTH, chamfer=CHAMFER_EDGE), RIB_THICKNESS), z=-RIB_THICKNESS)
s3d.join(base, rib)
outer = s3d.at(s3d.extrude("frame_outer", s3d.polygon(8, FRAME_OUTER_DIAMETER), FRAME_HEIGHT), z=BASE_THICKNESS)
inner_tool = s3d.at(s3d.extrude("frame_opening", s3d.polygon(8, FRAME_INNER_DIAMETER), FRAME_HEIGHT), z=BASE_THICKNESS)
s3d.cut(outer, inner_tool)
s3d.join(base, outer)
s3d.hole(base, SCREW_HOLE_DIAMETER, on=s3d.grid(4, 3, HOLE_SPACING_X, HOLE_SPACING_Y).move(x=-1.5 * HOLE_SPACING_X, y=-HOLE_SPACING_Y), depth=BASE_THICKNESS + FRAME_HEIGHT + RIB_THICKNESS)
