import sand3d as s3d

COVER_LENGTH = 80.0
COVER_WIDTH = 50.0
COVER_THICKNESS = 8.0
CORNER_RADIUS = 5.0
RECESS_LENGTH = 30.0
RECESS_WIDTH = 20.0
RECESS_DEPTH = 3.0
HOLE_DIAMETER = 6.0
HOLE_OFFSET_X = 0.0
HOLE_OFFSET_Y = 0.0
TAB_LENGTH = 10.0
TAB_WIDTH = 5.0
TAB_HEIGHT = 3.0
RIB_LENGTH = 60.0
RIB_WIDTH = 5.0
RIB_THICKNESS = 2.0
RIB_OFFSET_Y = 15.0
CHAMFER_DISTANCE = 0.5
RECESS_CORNER_FILLET = 2.0

base = s3d.extrude("Cover", s3d.rect(COVER_LENGTH, COVER_WIDTH, r=CORNER_RADIUS), COVER_THICKNESS)
recess_tool = s3d.extrude("Recess", s3d.rect(RECESS_LENGTH, RECESS_WIDTH, r=RECESS_CORNER_FILLET), 2 * COVER_THICKNESS + RECESS_DEPTH)
recess_tool = s3d.at(recess_tool, z=-COVER_THICKNESS)
s3d.cut(base, recess_tool)
tab = s3d.extrude("Tab", s3d.rect(TAB_LENGTH, TAB_WIDTH), TAB_HEIGHT)
tab = s3d.at(tab, z=COVER_THICKNESS)
tab_frames = [s3d.Frame((0, COVER_WIDTH / 2 - TAB_WIDTH / 2, 0)), s3d.Frame((0, -COVER_WIDTH / 2 + TAB_WIDTH / 2, 0)), s3d.Frame((-COVER_LENGTH / 2 + TAB_LENGTH / 2, 0, 0)), s3d.Frame((COVER_LENGTH / 2 - TAB_LENGTH / 2, 0, 0))]
s3d.join(base, s3d.at(tab, on=tab_frames))
s3d.chamfer(base, CHAMFER_DISTANCE, angle=89.0)