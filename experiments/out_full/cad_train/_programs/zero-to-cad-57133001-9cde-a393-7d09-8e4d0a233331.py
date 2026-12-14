import sand3d as s3d

BASE_WIDTH = 60.0
BASE_DEPTH = 30.0
BASE_HEIGHT = 8.0
TAB_WIDTH = 20.0
TAB_LENGTH = 15.0
HOLE_DIAMETER = 5.0
HOLE_CBORE_DIAMETER = 8.0
HOLE_CBORE_DEPTH = 4.0
CHAMFER = 0.5
RIB_WIDTH = 4.0
RIB_DEPTH = 4.0
RIB_HEIGHT = 2.0
RIB_SPACING = 10.0
LIP_THICKNESS = 2.0
LIP_HEIGHT = 1.0

outline = s3d.poly([
    (-BASE_WIDTH / 2, -BASE_DEPTH / 2),
    ( BASE_WIDTH / 2, -BASE_DEPTH / 2),
    ( BASE_WIDTH / 2,  BASE_DEPTH / 2),
    ( TAB_WIDTH / 2,   BASE_DEPTH / 2),
    ( TAB_WIDTH / 2,   BASE_DEPTH / 2 + TAB_LENGTH),
    (-TAB_WIDTH / 2,   BASE_DEPTH / 2 + TAB_LENGTH),
    (-TAB_WIDTH / 2,   BASE_DEPTH / 2),
    (-BASE_WIDTH / 2,  BASE_DEPTH / 2),
], chamfer=CHAMFER)
part = s3d.extrude("Part", outline, BASE_HEIGHT)
part = s3d.at(part, z=-BASE_HEIGHT / 2)

panel = s3d.rect(BASE_WIDTH - LIP_THICKNESS, BASE_DEPTH - LIP_THICKNESS)
s3d.pocket(part, panel, depth=LIP_HEIGHT, on=part.face("top"))
recess_tool = s3d.extrude("BottomRecess", s3d.rect(RIB_WIDTH, RIB_DEPTH), RIB_HEIGHT)
recess_frames = s3d.grid(5, 2, RIB_SPACING, RIB_SPACING, on=part.face("bottom")).move(x=0, y=0)
s3d.pocket(part, s3d.rect(RIB_WIDTH, RIB_DEPTH), depth=RIB_HEIGHT, on=recess_frames)
s3d.hole(part, HOLE_DIAMETER, on=(0, BASE_DEPTH / 2 + TAB_LENGTH / 2), cbore=(HOLE_CBORE_DIAMETER, HOLE_CBORE_DEPTH))