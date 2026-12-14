import sand3d as s3d

OUTER_DIAMETER = 80
INNER_DIAMETER = 60
CAP_HEIGHT = 20
RIM_HEIGHT = 5
RIM_FILLET_RADIUS = 3
TAB_WIDTH = 15
TAB_LENGTH = 30
SLOT_WIDTH = 5
SLOT_LENGTH = 30
SLOT_SPACING = 8
NUM_SLOTS = 4
CHAMFER_SIZE = 1

cap = s3d.cylinder("cap", OUTER_DIAMETER, CAP_HEIGHT)
cavity = s3d.cylinder("cavity", INNER_DIAMETER, CAP_HEIGHT - RIM_HEIGHT)
s3d.cut(cap, cavity)
tab = s3d.at(s3d.box("tab", TAB_WIDTH, TAB_LENGTH, CAP_HEIGHT), x=OUTER_DIAMETER / 2)
s3d.join(cap, tab)
s3d.fillet(cap, RIM_FILLET_RADIUS, edges="top")
s3d.chamfer(cap, CHAMFER_SIZE, edges="bottom")
slots = s3d.at(s3d.box("slot", SLOT_WIDTH, SLOT_LENGTH, RIM_HEIGHT * 1.5), on=s3d.grid(NUM_SLOTS, 1, SLOT_SPACING).move(z=CAP_HEIGHT - RIM_HEIGHT * 1.5))
s3d.cut(cap, slots)