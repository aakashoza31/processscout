import sand3d as s3d

PANEL_WIDTH = 90.0
PANEL_HEIGHT = 70.0
PANEL_THICKNESS = 6.0
WALL_THICKNESS = 2.0
DISPLAY_WIDTH = 50.0
DISPLAY_HEIGHT = 30.0
DISPLAY_DEPTH = 4.0
VENT_SLOT_WIDTH = 6.0
VENT_SLOT_HEIGHT = 20.0
VENT_SLOT_SPACING = 10.0
VENT_ROWS = 3
VENT_COLUMNS = 5
CHAMFER_DISTANCE = 0.8
SPLIT_PLANE = 0.0

panel = s3d.extrude("FrontPanel", s3d.poly([
    (0, 0), (35, 35),
    s3d.arc(center=(35, 25), r=10, start=90, end=0),
    (45, -25),
    s3d.arc(center=(35, -25), r=10, start=0, end=-90),
    (-35, -35),
    s3d.arc(center=(-35, -25), r=10, start=-90, end=-180),
    (-45, 15),
    s3d.arc(center=(-35, 25), r=10, start=180, end=90),
]) , PANEL_THICKNESS)
cavity = s3d.at(s3d.box("InteriorCavity", PANEL_WIDTH - 2 * WALL_THICKNESS, PANEL_HEIGHT - 2 * WALL_THICKNESS, PANEL_THICKNESS - WALL_THICKNESS), z=WALL_THICKNESS)
s3d.cut(panel, cavity)
vent = s3d.at(s3d.box("VentSlot", VENT_SLOT_WIDTH, VENT_SLOT_HEIGHT, PANEL_THICKNESS / 2), z=PANEL_THICKNESS / 4)
vents = s3d.at(vent, on=s3d.grid(VENT_COLUMNS, VENT_ROWS, VENT_SLOT_WIDTH + VENT_SLOT_SPACING, VENT_SLOT_HEIGHT + VENT_SLOT_SPACING))
s3d.cut(panel, vents)
s3d.chamfer(panel, CHAMFER_DISTANCE, edges="top", angle=30)
