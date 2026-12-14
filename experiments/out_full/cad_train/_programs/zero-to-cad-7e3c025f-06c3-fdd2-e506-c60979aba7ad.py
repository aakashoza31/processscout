import sand3d as s3d
import math

OUTER_WIDTH = 80
OUTER_HEIGHT = 40
THICKNESS = 6
LENGTH = 100
FILLET_RADIUS = 3
CHAMFER_DIST = 1
HOLE_DIAMETER = 8
HOLE_SPACING = 15
HOLE_OFFSET = 20

INNER_WIDTH = OUTER_WIDTH - 2 * THICKNESS
INNER_HEIGHT = OUTER_HEIGHT - 2 * THICKNESS
HOLE_COUNT = int((LENGTH - 2 * HOLE_OFFSET) / HOLE_SPACING) + 1
TAB_THICKNESS = 4
TAB_HEIGHT = 20
TAB_LENGTH = 15
RIB_WIDTH = 6
RIB_HEIGHT = INNER_HEIGHT - 10
RIB_LENGTH = LENGTH - 20

channel = s3d.extrude("Channel", s3d.poly([
    (-OUTER_WIDTH / 2 + CHAMFER_DIST, -OUTER_HEIGHT / 2),
    (OUTER_WIDTH / 2 - CHAMFER_DIST, -OUTER_HEIGHT / 2),
    (OUTER_WIDTH / 2, -OUTER_HEIGHT / 2 + CHAMFER_DIST),
    s3d.arc(center=(OUTER_WIDTH / 2 - FILLET_RADIUS, OUTER_HEIGHT / 2 - FILLET_RADIUS), r=FILLET_RADIUS, start=0, end=90),
    (-OUTER_WIDTH / 2 + FILLET_RADIUS, OUTER_HEIGHT / 2),
    s3d.arc(center=(-OUTER_WIDTH / 2 + FILLET_RADIUS, OUTER_HEIGHT / 2 - FILLET_RADIUS), r=FILLET_RADIUS, start=90, end=180),
    (-OUTER_WIDTH / 2, -OUTER_HEIGHT / 2 + CHAMFER_DIST),
]), LENGTH)
inner = s3d.at(s3d.box("inner cut", INNER_WIDTH, INNER_HEIGHT, LENGTH), y=THICKNESS / 2)
s3d.cut(channel, inner)
hole_frames = s3d.grid(1, HOLE_COUNT, 0, HOLE_SPACING, on=s3d.Frame((0, OUTER_HEIGHT / 2, HOLE_OFFSET), normal=(0, 1, 0), up=(0, 0, 1)))
s3d.hole(channel, HOLE_DIAMETER, on=hole_frames, depth=THICKNESS + 2)

def end_tab(z):
    tab = s3d.box("end tab", OUTER_WIDTH, TAB_THICKNESS, TAB_LENGTH)
    return s3d.at(tab, y=OUTER_HEIGHT / 2 + TAB_THICKNESS / 2, z=z)

tab_start = end_tab(0)
tab_end = end_tab(LENGTH - TAB_LENGTH)
rib = s3d.at(s3d.box("rib", RIB_WIDTH, RIB_HEIGHT, RIB_LENGTH), y=-OUTER_HEIGHT / 2 + THICKNESS + RIB_HEIGHT / 2, z=(LENGTH - RIB_LENGTH) / 2)
s3d.join(channel, [tab_start, tab_end, rib])
s3d.transform(channel, y=-THICKNESS / 3)