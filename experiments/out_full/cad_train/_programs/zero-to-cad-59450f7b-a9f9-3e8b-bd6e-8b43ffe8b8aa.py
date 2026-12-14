import sand3d as s3d

CAP_OUTER_DIAMETER = 80.0
CAP_THICKNESS = 5.0
CAP_HEIGHT = 30.0
BEARING_SEAT_DIAMETER = 30.0
BEARING_SEAT_HEIGHT = 8.0
VENT_SLOT_WIDTH = 6.0
VENT_SLOT_HEIGHT = 15.0
CHAMFER_SIZE = 1.0

outer_radius = CAP_OUTER_DIAMETER / 2
inner_radius = outer_radius - CAP_THICKNESS
cap = s3d.revolve("Cap", [(0, 0), (outer_radius, 0), (outer_radius, CAP_HEIGHT - BEARING_SEAT_HEIGHT), (inner_radius, CAP_HEIGHT - BEARING_SEAT_HEIGHT), (inner_radius, CAP_HEIGHT), (0, CAP_HEIGHT)])
cap = s3d.transform(cap, rx=-90, y=-18.5, z=40)
seat = s3d.at(s3d.cylinder("BearingSeat", BEARING_SEAT_DIAMETER, BEARING_SEAT_HEIGHT), y=3.5, z=40)
slot = s3d.at(s3d.box("vent cutter", CAP_THICKNESS + 4, VENT_SLOT_HEIGHT, VENT_SLOT_WIDTH), x=inner_radius + CAP_THICKNESS / 2, y=-18.5 + CAP_HEIGHT / 2 + 4, z=40)
s3d.cut(cap, slot)
s3d.chamfer(cap, CHAMFER_SIZE, edges="top")
s3d.merge(cap, seat)