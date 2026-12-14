import sand3d as s3d

BAR_LENGTH = 80.0
BAR_WIDTH = 30.0
BAR_HEIGHT = 12.0
CHAMFER = 0.5
SLOT_WIDTH = 10.0
SLOT_HEIGHT = 6.0
SLOT_DEPTH_MARGIN = 2.0
HOLE_DIAMETER = 4.0
HOLE_SPACING = 15.0
HOLE_START = 10.0
TAB_LENGTH = 20.0
TAB_WIDTH = 8.0
TAB_HEIGHT = 4.0
TAB_OFFSET = 5.0

base = s3d.box("Bar", BAR_LENGTH, BAR_WIDTH, BAR_HEIGHT)
s3d.chamfer(base, CHAMFER, angle=30)
slot_face = s3d.Frame((0, BAR_WIDTH / 2, BAR_HEIGHT / 2), normal=(0, 1, 0), up=(0, 0, 1))
s3d.pocket(base, s3d.rect(SLOT_WIDTH, SLOT_HEIGHT), depth=BAR_WIDTH - 2 * SLOT_DEPTH_MARGIN, on=slot_face)
s3d.hole(base, HOLE_DIAMETER, on=[(10.0, 0), (25.0, 0), (40.0, 0), (55.0, 0), (70.0, 0)])
tab = s3d.at(s3d.box("Mounting tab", TAB_LENGTH, TAB_WIDTH, TAB_HEIGHT), x=-BAR_LENGTH / 2 + TAB_OFFSET + TAB_LENGTH / 2, y=0, z=BAR_HEIGHT)
s3d.join(base, tab)