import sand3d as s3d

PANEL_WIDTH = 20.0
PANEL_HEIGHT = 16.0
PANEL_DEPTH = 1.5
RIM_HEIGHT = 3.0
RIM_THICKNESS = 1.5
SLOT_LENGTH = PANEL_WIDTH - 2.0 * RIM_THICKNESS
SLOT_WIDTH = 1.5
LEG_WIDTH = 3.0
LEG_HEIGHT = 3.0
LEG_OFFSET = 7.0
LEG_DEPTH = PANEL_DEPTH
HOLE_RADIUS = 1.25
HOLE_CENTER_X = 6.0
HOLE_CENTER_Y = 2.0
BEVEL_RADIUS = 0.25

panel = s3d.at(s3d.box("panel", PANEL_WIDTH, PANEL_HEIGHT, PANEL_DEPTH), y=0)
rim_y = PANEL_HEIGHT / 2.0 - RIM_THICKNESS / 2.0
rim_z = PANEL_DEPTH
upper = s3d.at(s3d.box("upper rim", PANEL_WIDTH, RIM_THICKNESS, RIM_HEIGHT), y=rim_y, z=rim_z)
left = s3d.at(s3d.box("left rim", RIM_THICKNESS, PANEL_HEIGHT - RIM_THICKNESS, RIM_HEIGHT), x=-PANEL_WIDTH / 2.0 + RIM_THICKNESS / 2.0, y=-RIM_THICKNESS / 2.0, z=rim_z)
right = s3d.transform(s3d.copy(left), mirror="x")
legs = s3d.at(s3d.box("feet", LEG_WIDTH, LEG_HEIGHT, LEG_DEPTH), on=s3d.grid(2, 1, LEG_OFFSET * 2.0), y=-PANEL_HEIGHT / 2.0 - LEG_HEIGHT / 2.0)
body = s3d.join(panel, upper, left, right, legs)
slot = s3d.at(s3d.box("slot tool", SLOT_LENGTH, SLOT_WIDTH, RIM_HEIGHT + PANEL_DEPTH), y=PANEL_HEIGHT / 2.0 - RIM_THICKNESS - SLOT_WIDTH / 2.0)
s3d.cut(body, slot)
s3d.hole(body, HOLE_RADIUS * 2.0, depth=LEG_DEPTH + 2.0, on=s3d.ring(2, HOLE_CENTER_X).move(y=HOLE_CENTER_Y - PANEL_HEIGHT / 2.0, z=LEG_DEPTH / 2.0).turn(rx=90))
s3d.chamfer(body, BEVEL_RADIUS, angle=25.0)
