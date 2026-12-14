import sand3d as s3d

CAP_HEIGHT = 30.0
CAP_OUTER_RADIUS = 20.0
WALL_THICKNESS = 3.0
BASE_THICKNESS = 5.0
TAB_WIDTH = 8.0
TAB_HEIGHT = 10.0
TAB_THICKNESS = WALL_THICKNESS
TAB_FLEX_LENGTH = 12.0
TAB_GAP = 0.5
VENT_SLOT_WIDTH = 15.0
VENT_SLOT_HEIGHT = 8.0
VENT_SLOT_OFFSET = 5.0
RIB_THICKNESS = 2.0
RIB_COUNT = 4

inner_radius = CAP_OUTER_RADIUS - WALL_THICKNESS
rib_center_r = inner_radius + RIB_THICKNESS / 2 - 0.2
vent_cut_length = 2 * CAP_OUTER_RADIUS + 5
inner_cavity_height = CAP_HEIGHT - BASE_THICKNESS - WALL_THICKNESS
inner_cavity_center_z = BASE_THICKNESS + inner_cavity_height / 2

cap = s3d.cylinder("cap", 2 * CAP_OUTER_RADIUS, CAP_HEIGHT)
cavity = s3d.at(s3d.cylinder("cavity", 2 * inner_radius, inner_cavity_height), z=inner_cavity_center_z - inner_cavity_height / 2)
s3d.cut(cap, cavity)
ribs = s3d.at(s3d.box("rib", RIB_THICKNESS, CAP_HEIGHT - BASE_THICKNESS, RIB_THICKNESS), on=s3d.ring(RIB_COUNT, rib_center_r), z=0)
s3d.join(cap, ribs)
tab = s3d.at(s3d.box("tab", TAB_WIDTH, TAB_FLEX_LENGTH, TAB_THICKNESS), x=CAP_OUTER_RADIUS, z=0)
s3d.join(cap, tab)
flex_gap = s3d.at(s3d.box("flex gap", TAB_GAP * 2, TAB_FLEX_LENGTH - TAB_HEIGHT, TAB_WIDTH), x=CAP_OUTER_RADIUS + TAB_THICKNESS - TAB_GAP, z=0)
s3d.cut(cap, flex_gap)
vent = s3d.at(s3d.box("vent", vent_cut_length, VENT_SLOT_WIDTH, VENT_SLOT_HEIGHT), y=VENT_SLOT_OFFSET, z=0)
s3d.cut(cap, vent)