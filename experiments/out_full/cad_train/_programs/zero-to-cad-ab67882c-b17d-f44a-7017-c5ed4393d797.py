import sand3d as s3d
import math

OUTER_RADIUS = 35.0
STEP_RADIUS = 20.0
HUB_RADIUS = 4.5
FLANGE_THICKNESS = 10.0
STEP_HEIGHT = 5.0
HUB_HEIGHT = 15.0
TAB_LENGTH = 20.0
TAB_WIDTH = 10.0
TAB_THICKNESS = FLANGE_THICKNESS
OVERLAP = 2.0
SLOT_WIDTH = 2.0
SLOT_LENGTH = 8.0
HOLE_COUNT = 8
HOLE_PITCH_RADIUS = 25.0
HOLE_DIA = 6.5
COUNTERSINK_DIA = 12.0
COUNTERSINK_ANGLE = 82.0
CHAMFER_DIST = 1.0

base = s3d.cylinder("flange", 2 * OUTER_RADIUS, FLANGE_THICKNESS)
step = s3d.at(s3d.cylinder("step", 2 * STEP_RADIUS, STEP_HEIGHT), z=FLANGE_THICKNESS)
s3d.join(base, step)
hub_lower_height = HUB_HEIGHT - CHAMFER_DIST
hub = s3d.at(s3d.cylinder("hub", 2 * HUB_RADIUS, hub_lower_height), z=FLANGE_THICKNESS + STEP_HEIGHT)
hub_cap = s3d.at(s3d.cone("hub bevel", 2 * HUB_RADIUS, CHAMFER_DIST, d2=2 * (HUB_RADIUS - CHAMFER_DIST)), z=FLANGE_THICKNESS + STEP_HEIGHT + hub_lower_height)
s3d.join(hub, hub_cap)
s3d.join(base, hub)
tab_center_x = OUTER_RADIUS - OVERLAP + TAB_LENGTH / 2
tab = s3d.at(s3d.box("tab", TAB_LENGTH, TAB_WIDTH, TAB_THICKNESS), x=tab_center_x)
s3d.join(base, tab)
slot = s3d.at(s3d.box("slot tool", SLOT_LENGTH, SLOT_WIDTH, TAB_THICKNESS / 2), x=tab_center_x, z=TAB_THICKNESS / 4)
s3d.cut(base, slot)
s3d.hole(base, HOLE_DIA, depth=FLANGE_THICKNESS + STEP_HEIGHT + HUB_HEIGHT, on=s3d.ring(HOLE_COUNT, HOLE_PITCH_RADIUS), csk=(COUNTERSINK_DIA, COUNTERSINK_ANGLE))