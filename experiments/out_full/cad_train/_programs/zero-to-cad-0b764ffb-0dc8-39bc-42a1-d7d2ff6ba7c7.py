import sand3d as s3d

OUTER_WIDTH = 80.0
OUTER_HEIGHT = 50.0
THICKNESS = 4.0
CAVITY_WIDTH = 40.0
CAVITY_HEIGHT = 20.0
CAVITY_FILLET = 0.9
HOLE_DIAMETER = 3.0
HOLE_SPACING = 20.0
CHAMFER_DIST = 0.5
RIB_WIDTH = 5.0
RIB_HEIGHT = 10.0
RIB_SPACING = 10.0
RIB_DEPTH = THICKNESS / 2.0
TAB_WIDTH = 12.0
TAB_HEIGHT = 4.0
SLOT_WIDTH = 2.0
SLOT_LENGTH = 8.0

base = s3d.extrude("Plate", s3d.rect(OUTER_WIDTH, OUTER_HEIGHT), THICKNESS)
tabs = s3d.at(s3d.extrude("Tab", s3d.rect(TAB_WIDTH, TAB_HEIGHT), THICKNESS), on=[s3d.Frame((-OUTER_WIDTH / 2 - TAB_WIDTH / 2, 0, 0)), s3d.Frame((OUTER_WIDTH / 2 + TAB_WIDTH / 2, 0, 0))])
s3d.join(base, tabs)
s3d.chamfer(base, CHAMFER_DIST, edges="top", angle=30)
s3d.cut(base, s3d.extrude("Cavity", s3d.rect(CAVITY_WIDTH, CAVITY_HEIGHT, r=CAVITY_FILLET), 2 * THICKNESS, both=True))
s3d.hole(base, HOLE_DIAMETER, on=s3d.grid(3, 1, HOLE_SPACING))
s3d.pocket(base, s3d.rect(RIB_WIDTH, RIB_HEIGHT), depth=RIB_DEPTH, on=s3d.grid(7, 1, RIB_SPACING).move(y=OUTER_HEIGHT / 2 - RIB_WIDTH / 2).move(z=THICKNESS))
slot_tool = s3d.extrude("Slot", s3d.rect(SLOT_LENGTH, SLOT_WIDTH), 2 * THICKNESS, both=True)
slots = s3d.at(slot_tool, on=[s3d.Frame((-OUTER_WIDTH / 2 - TAB_WIDTH / 2, 0, 0)), s3d.Frame((OUTER_WIDTH / 2 + TAB_WIDTH / 2, 0, 0))])
s3d.cut(base, slots)
