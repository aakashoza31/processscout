import sand3d as s3d

RAIL_RADIUS = 15.0
RAIL_LENGTH = 60.0
SPLIT_GAP = 1.0
PORT_DIAMETER = 5.0
PORT_SPACING = 12.0
NUM_PORTS = 3
PORT_OFFSET_FROM_END = 10.0
FILLET_RADIUS = 2.0
CUTTER_LENGTH = RAIL_RADIUS * 2 + 2
CUTTER_EXTRA_DEPTH = 2.0

rail = s3d.cylinder("Rail", RAIL_RADIUS * 2, RAIL_LENGTH)
slot = s3d.at(s3d.box("Split slot", CUTTER_LENGTH, SPLIT_GAP, RAIL_LENGTH + CUTTER_EXTRA_DEPTH), x=CUTTER_LENGTH / 2)
s3d.cut(rail, slot)
port = s3d.at(s3d.cylinder("Port cutter", PORT_DIAMETER, CUTTER_LENGTH), y=RAIL_RADIUS - PORT_DIAMETER / 2)
frames = s3d.grid(1, NUM_PORTS, 0, PORT_SPACING).turn(ry=90).move(z=PORT_OFFSET_FROM_END)
s3d.cut(rail, s3d.at(port, on=frames))
s3d.fillet(rail, FILLET_RADIUS, edges="top")