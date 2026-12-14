import sand3d as s3d

OUTER_DIAMETER = 60.0
WALL_THICKNESS = 5.0
HEIGHT = 80.0
FILLET_RADIUS = 2.0
CHAMFER_DISTANCE = 1.0
VENT_DIAMETER = 6.0
VENT_ROW_SPACING = 12.0
TAB_WIDTH = 15.0
TAB_HEIGHT = 5.0
INNER_RADIUS = OUTER_DIAMETER / 2 - WALL_THICKNESS
VENT_Z_CENTER = HEIGHT * 0.5
VENT_ROWS = 3
VENT_ANGLE_STEP = 30.0
VENTS_PER_ROW = int(360 / VENT_ANGLE_STEP)
VENT_RADIUS = INNER_RADIUS + WALL_THICKNESS / 2

housing = s3d.tube("Housing", OUTER_DIAMETER, 2 * INNER_RADIUS, HEIGHT)
s3d.fillet(housing, FILLET_RADIUS, edges="top")
tab = s3d.box("Mounting tab", WALL_THICKNESS, TAB_WIDTH, TAB_HEIGHT)
tab = s3d.at(tab, x=VENT_RADIUS, z=VENT_Z_CENTER - TAB_HEIGHT / 2)
s3d.join(housing, tab)

vent = s3d.cylinder("Vent cutter", VENT_DIAMETER, WALL_THICKNESS + 1.0)
frames = s3d.ring(VENTS_PER_ROW, VENT_RADIUS).move(z=VENT_Z_CENTER - VENT_ROW_SPACING)
frames = [frame.move(z=row * VENT_ROW_SPACING) for row, frame in enumerate(frames)]
vent_tools = s3d.at(vent, on=frames, rx=90)
s3d.cut(housing, vent_tools)
s3d.chamfer(housing, CHAMFER_DISTANCE, edges="bottom", angle=45)
