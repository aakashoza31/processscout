import sand3d as s3d

OUTER_RADIUS = 45.0
BASE_THICKNESS = 8.0
BOSS_RADIUS = 20.0
BOSS_HEIGHT = 12.0
CENTRAL_HOLE_DIAMETER = 10.0
CHAMFER_SIZE = 1.0
TAB_LENGTH = 30.0
TAB_WIDTH = 12.0
TAB_HEIGHT = 6.0
SLOT_LENGTH = 20.0
SLOT_WIDTH = 4.0
TAB_OVERLAP = 0.5

PROFILE_TOP_HEIGHT = BASE_THICKNESS + BOSS_HEIGHT
TAB_CENTER_X = OUTER_RADIUS - TAB_OVERLAP
CUTTER_EXTRA_DEPTH = TAB_HEIGHT

body = s3d.revolve("Body", [(OUTER_RADIUS, 0), (OUTER_RADIUS, BASE_THICKNESS), (BOSS_RADIUS, PROFILE_TOP_HEIGHT), (BOSS_RADIUS, 0)])
s3d.chamfer(body, CHAMFER_SIZE, angle=30)

def make_tab(name, center_x):
    tab = s3d.at(s3d.box(name, TAB_LENGTH, TAB_WIDTH, TAB_HEIGHT), x=center_x)
    cutter = s3d.at(s3d.box(name + " slot cutter", SLOT_LENGTH, SLOT_WIDTH, TAB_HEIGHT + CUTTER_EXTRA_DEPTH), x=center_x, z=-TAB_HEIGHT / 2)
    s3d.cut(tab, cutter)
    return tab

right_tab = make_tab("Right tab", TAB_CENTER_X)
left_tab = make_tab("Left tab", -TAB_CENTER_X)
s3d.join(body, right_tab, left_tab)