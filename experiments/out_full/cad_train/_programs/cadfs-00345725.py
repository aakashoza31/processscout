import sand3d as s3d
OUTER_WIDTH = 77.9
OUTER_LENGTH = 158.2
OUTER_RADIUS = 11.2
WALL_HEIGHT = 7.0
BOTTOM_THICKNESS = 2.4
INNER_WIDTH = 70.0
INNER_LENGTH = 150.3
INNER_RADIUS = 8.0
SLOT_LENGTH = 10.0
SLOT_HEIGHT = 3.8
SLOT_DEPTH = 12.0
SLOT_Z = 4.8
PORT_WIDTH = 14.0
PORT_HEIGHT = 4.5
PORT_DEPTH = 12.0
PORT_Z = 3.5
case = s3d.extrude("Case", s3d.rect(OUTER_WIDTH, OUTER_LENGTH, r=OUTER_RADIUS), WALL_HEIGHT)
cavity = s3d.at(s3d.extrude("Cavity", s3d.rect(INNER_WIDTH, INNER_LENGTH, r=INNER_RADIUS), WALL_HEIGHT - BOTTOM_THICKNESS + 2.0), z=BOTTOM_THICKNESS)
s3d.cut(case, cavity)
long_side_positions = [-OUTER_LENGTH / 2 + 18.0, -OUTER_LENGTH / 2 + 34.0, OUTER_LENGTH / 2 - 27.0]
for x in (-OUTER_WIDTH / 2, OUTER_WIDTH / 2):
    for y in long_side_positions:
        tool = s3d.at(s3d.box("Side slot tool", SLOT_DEPTH, SLOT_LENGTH, SLOT_HEIGHT), x=x, y=y, z=SLOT_Z - SLOT_HEIGHT / 2)
        s3d.cut(case, tool)
for x in (-OUTER_WIDTH / 2, OUTER_WIDTH / 2):
    tool = s3d.at(s3d.box("Upper slot tool", SLOT_DEPTH, 7.0, 3.2), x=x, y=OUTER_LENGTH / 2 - 12.0, z=SLOT_Z - 1.6)
    s3d.cut(case, tool)
port = s3d.at(s3d.box("Port tool", PORT_WIDTH, PORT_DEPTH, PORT_HEIGHT), y=-OUTER_LENGTH / 2, z=PORT_Z - PORT_HEIGHT / 2)
s3d.cut(case, port)
s3d.chamfer(case, 1.25, angle=25)
