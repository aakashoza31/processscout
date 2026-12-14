import sand3d as s3d

BODY_LENGTH = 80.0
OUTER_DIAMETER = 50.0
WALL_THICKNESS = 2.0
SLOT_WIDTH = 8.0
SLOT_MARGIN = 5.0
VENT_HOLE_DIAMETER = 3.0
VENT_HOLE_DEPTH = 4.0
VENT_HOLE_COUNT = 8
VENT_HOLE_PATTERN_RADIUS = 18.0
INLET_DIAMETER = 6.0
RIB_WIDTH = 4.0
RIB_HEIGHT = 20.0
RIB_THICKNESS = 1.5
CHAMFER_SIZE = 0.5

inner_radius = OUTER_DIAMETER / 2 - WALL_THICKNESS
slot_center = OUTER_DIAMETER / 2 - WALL_THICKNESS / 2
base_shift = RIB_HEIGHT / 2
body = s3d.at(s3d.cylinder("Body", OUTER_DIAMETER, BODY_LENGTH), z=base_shift)
cavity = s3d.at(s3d.cylinder("Inner cavity", 2 * inner_radius, BODY_LENGTH - 2 * WALL_THICKNESS), z=base_shift + WALL_THICKNESS)
s3d.cut(body, cavity)
slot = s3d.at(s3d.box("Slot cutter", SLOT_WIDTH, BODY_LENGTH - 2 * SLOT_MARGIN, WALL_THICKNESS), x=SLOT_WIDTH / 2, y=slot_center - (BODY_LENGTH - 2 * SLOT_MARGIN) / 2, z=base_shift - WALL_THICKNESS / 2)
s3d.cut(body, slot)
inlet = s3d.at(s3d.cylinder("Inlet cutter", INLET_DIAMETER, WALL_THICKNESS + 2), x=(WALL_THICKNESS + 2) / 2, y=slot_center, z=base_shift, ry=90)
s3d.cut(body, inlet)
ribs = s3d.at(s3d.box("Rib", RIB_WIDTH, RIB_THICKNESS, RIB_HEIGHT), on=s3d.ring(4, 0))
ribs = s3d.at(ribs, x=RIB_WIDTH / 2, y=slot_center + RIB_THICKNESS / 2)
s3d.join(body, ribs)
s3d.hole(body, VENT_HOLE_DIAMETER, depth=VENT_HOLE_DEPTH, on=s3d.ring(VENT_HOLE_COUNT, VENT_HOLE_PATTERN_RADIUS).move(z=BODY_LENGTH + base_shift))