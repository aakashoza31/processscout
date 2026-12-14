import sand3d as s3d

OUTER_DIAMETER = 80.0
CAP_HEIGHT = 20.0
WALL_THICKNESS = 5.0
BOSS_DIAMETER = 30.0
BOSS_HEIGHT = 10.0
PIN_DIAMETER = 5.0
FILLET_RADIUS = 0.5
CHAMFER_SIZE = 1.0
VENT_SLOT_WIDTH = 12.0
VENT_SLOT_HEIGHT = 4.0
VENT_SLOT_SPACING = 20.0
TAB_WIDTH = 10.0
TAB_LENGTH = 20.0
TAB_HEIGHT = 4.0

cap = s3d.cylinder("cap", OUTER_DIAMETER, CAP_HEIGHT)
cavity = s3d.at(s3d.cylinder("cavity", OUTER_DIAMETER - 2 * WALL_THICKNESS, CAP_HEIGHT - 2 * WALL_THICKNESS), z=WALL_THICKNESS)
s3d.cut(cap, cavity)
boss = s3d.at(s3d.cylinder("boss", BOSS_DIAMETER, BOSS_HEIGHT), z=CAP_HEIGHT)
s3d.join(cap, boss)
s3d.chamfer(cap, CHAMFER_SIZE, edges="top")
s3d.hole(cap, PIN_DIAMETER, on=(0, 0))
vent_offset = OUTER_DIAMETER / 2 - WALL_THICKNESS / 2
vent_frames = [s3d.Frame((0, vent_offset, CAP_HEIGHT / 2 - VENT_SLOT_HEIGHT / 2)), s3d.Frame((0, -vent_offset, CAP_HEIGHT / 2 - VENT_SLOT_HEIGHT / 2))]
vent_tool = s3d.at(s3d.box("vent", VENT_SLOT_WIDTH, WALL_THICKNESS + 0.2, VENT_SLOT_HEIGHT), on=vent_frames)
s3d.cut(cap, vent_tool)
tab_offset = vent_offset - TAB_LENGTH / 2
tab_frames = [s3d.Frame((0, tab_offset, -TAB_HEIGHT)), s3d.Frame((0, -tab_offset, -TAB_HEIGHT))]
tabs = s3d.at(s3d.box("tab", TAB_WIDTH, TAB_LENGTH, TAB_HEIGHT), on=tab_frames)
s3d.join(cap, tabs)