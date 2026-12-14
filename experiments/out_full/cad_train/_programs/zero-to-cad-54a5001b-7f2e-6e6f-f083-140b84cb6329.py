import sand3d as s3d

OUTER_DIAMETER = 80.0
LENGTH = 100.0
WALL_THICKNESS = 3.0
HOLE_DIAMETER = 8.0
HOLE_SPACING = 30.0
NUM_HOLES = 3
VENT_SLOT_WIDTH = 5.0
VENT_SLOT_HEIGHT = 30.0
VENT_SLOT_SPACING = 20.0
RIB_WIDTH = 10.0
RIB_HEIGHT = 6.0
RIB_SPACING = 20.0
SNAP_LIP_WIDTH_FACTOR = 0.6
SNAP_LIP_THICKNESS = WALL_THICKNESS * 2

outer_radius = OUTER_DIAMETER / 2
inner_radius = outer_radius - WALL_THICKNESS
body = s3d.cylinder("body", OUTER_DIAMETER, LENGTH)
s3d.at(body, z=SNAP_LIP_THICKNESS)
cavity = s3d.at(s3d.cylinder("cavity", inner_radius * 2, LENGTH - WALL_THICKNESS), z=SNAP_LIP_THICKNESS + WALL_THICKNESS)
s3d.cut(body, cavity)
top_plate = s3d.at(s3d.cylinder("top_plate", OUTER_DIAMETER, WALL_THICKNESS), z=SNAP_LIP_THICKNESS + LENGTH - WALL_THICKNESS)
s3d.join(body, top_plate)
lip = s3d.at(s3d.box("bottom_lip", OUTER_DIAMETER * SNAP_LIP_WIDTH_FACTOR, SNAP_LIP_THICKNESS, SNAP_LIP_THICKNESS), z=0)
s3d.join(body, lip)
s3d.hole(body, HOLE_DIAMETER, depth=WALL_THICKNESS * 2, on=s3d.grid(NUM_HOLES, 1, HOLE_SPACING).move(z=SNAP_LIP_THICKNESS + LENGTH))
s3d.pocket(body, s3d.rect(VENT_SLOT_WIDTH, VENT_SLOT_HEIGHT), depth=WALL_THICKNESS * 2, on=s3d.grid(1, 5, 0, VENT_SLOT_SPACING).move(z=SNAP_LIP_THICKNESS + LENGTH))
ribs = s3d.at(s3d.box("rib", RIB_WIDTH, RIB_HEIGHT, WALL_THICKNESS), on=s3d.grid(4, 1, RIB_SPACING), z=SNAP_LIP_THICKNESS + LENGTH)
s3d.join(body, ribs)