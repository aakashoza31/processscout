import sand3d as s3d

FRAME_LENGTH = 80.0
FRAME_WIDTH = 60.0
FRAME_THICKNESS = 8.0
CAVITY_MARGIN = 4.0
TAB_WIDTH = 20.0
TAB_HEIGHT = 30.0
TAB_THICKNESS = FRAME_THICKNESS
TAB_FLANGE_THICKNESS = 4.0
MOUNT_HOLE_DIA = 6.0
TAB_HOLE_DIA = 5.0
CHAMFER_DIST = 1.0

frame = s3d.extrude("frame", s3d.rect(FRAME_LENGTH, FRAME_WIDTH), FRAME_THICKNESS)
cavity = s3d.at(s3d.extrude("cavity", s3d.rect(FRAME_LENGTH - 2 * CAVITY_MARGIN, FRAME_WIDTH - 2 * CAVITY_MARGIN), FRAME_THICKNESS + 2), z=-1)
s3d.cut(frame, cavity)
tab_tool = s3d.extrude("tab", s3d.rect(TAB_WIDTH, TAB_HEIGHT), TAB_THICKNESS)
tabs = s3d.at(tab_tool, on=[s3d.Frame((-FRAME_LENGTH / 2 - TAB_FLANGE_THICKNESS / 2, 0, 0)), s3d.Frame((FRAME_LENGTH / 2 + TAB_FLANGE_THICKNESS / 2, 0, 0))])
s3d.join(frame, tabs)
s3d.hole(frame, TAB_HOLE_DIA, on=[(-FRAME_LENGTH / 2 - TAB_FLANGE_THICKNESS / 2, 0), (FRAME_LENGTH / 2 + TAB_FLANGE_THICKNESS / 2, 0)])
rib = s3d.at(s3d.extrude("rib", s3d.rect(FRAME_LENGTH - 2 * CAVITY_MARGIN, 5), 2), z=FRAME_THICKNESS / 2)
s3d.join(frame, rib)