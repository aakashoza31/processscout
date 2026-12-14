import sand3d as s3d

CAP_DIAMETER = 60.0
CAP_HEIGHT = 15.0
WALL_THICKNESS = 4.0
LIP_HEIGHT = 3.0
LIP_DIAMETER = 70.0
LATCH_WIDTH = 15.0
LATCH_THICKNESS = 4.0
LATCH_HEIGHT = 10.0
VENT_DIAMETER = 6.0
VENT_CENTER_Z = 8.0
CHAMFER_SIZE = 0.8

inner_radius = CAP_DIAMETER / 2 - WALL_THICKNESS
outer_radius = CAP_DIAMETER / 2
lip_radius = LIP_DIAMETER / 2
total_height = CAP_HEIGHT + LIP_HEIGHT
cap = s3d.revolve("cap", [(inner_radius, 0), (outer_radius, 0), (outer_radius, CAP_HEIGHT), (lip_radius, CAP_HEIGHT), (lip_radius, total_height - CHAMFER_SIZE), (lip_radius - CHAMFER_SIZE, total_height), (inner_radius + CHAMFER_SIZE, total_height), (inner_radius, total_height - CHAMFER_SIZE)])
latch = s3d.at(s3d.box("latch", LATCH_THICKNESS, LATCH_WIDTH, LATCH_HEIGHT), x=outer_radius, z=CAP_HEIGHT * 0.6 - LATCH_HEIGHT / 2)
s3d.join(cap, latch)
s3d.hole(cap, VENT_DIAMETER, depth=WALL_THICKNESS + 2, on=s3d.local(cap, 0, outer_radius - WALL_THICKNESS / 2, VENT_CENTER_Z, ry=90))