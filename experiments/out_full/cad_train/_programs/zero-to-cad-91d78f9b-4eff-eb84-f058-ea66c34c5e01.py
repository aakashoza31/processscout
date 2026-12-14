import sand3d as s3d

HOPPER_LENGTH = 80.0
HOPPER_WIDTH = 60.0
HOPPER_HEIGHT = 70.0
WALL_THICKNESS = 2.5
INLET_FILLET_RADIUS = 5.0
VENT_SLOT_WIDTH = 12.0
VENT_SLOT_HEIGHT = 30.0
VENT_SLOT_OFFSET_FROM_BOTTOM = 15.0
TAB_WIDTH = 10.0
TAB_DEPTH = 15.0
TAB_THICKNESS = 4.0
CHAMFER_DISTANCE = 1.0

body = s3d.box("Hopper", HOPPER_LENGTH, HOPPER_WIDTH, HOPPER_HEIGHT)
s3d.shell(body, WALL_THICKNESS)
# The vent passes through the +X wall, centred 30 mm above the base.
vent = s3d.at(s3d.box("Vent cutter", HOPPER_WIDTH + WALL_THICKNESS, VENT_SLOT_WIDTH, VENT_SLOT_HEIGHT), x=HOPPER_LENGTH / 2 - (HOPPER_WIDTH + WALL_THICKNESS) / 2, y=0, z=VENT_SLOT_OFFSET_FROM_BOTTOM + VENT_SLOT_HEIGHT / 2)
s3d.cut(body, vent)
# Tabs sit on the top, one along each opposite Y edge.
tab_a = s3d.at(s3d.box("Mounting tab", TAB_WIDTH, TAB_DEPTH, TAB_THICKNESS), y=-(HOPPER_WIDTH / 2 - TAB_DEPTH / 2), z=HOPPER_HEIGHT)
tab_b = s3d.at(s3d.box("Mounting tab", TAB_WIDTH, TAB_DEPTH, TAB_THICKNESS), y=HOPPER_WIDTH / 2 - TAB_DEPTH / 2, z=HOPPER_HEIGHT)
s3d.join(body, tab_a, tab_b)