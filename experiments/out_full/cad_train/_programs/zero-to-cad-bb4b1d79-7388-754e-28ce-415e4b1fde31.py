import sand3d as s3d

OUTER_DIAMETER = 80.0
INNER_DIAMETER = 20.0
PLATE_THICKNESS = 5.0
COUNTERSINK_DIAMETER = 8.0
COUNTERSINK_ANGLE = 90.0
COUNTERSINK_DEPTH = 4.0
COUNTERSINK_COUNT = 6
COUNTERSINK_RADIUS = 30.0
SLOT_LENGTH = 12.0
SLOT_WIDTH = 4.0
SLOT_DEPTH = PLATE_THICKNESS
RIB_WIDTH = 4.0
RIB_LENGTH_OFFSET = 5.0
BOSS_DIAMETER = 10.0
BOSS_HEIGHT = 2.0
EDGE_CHAMFER = 0.5

outer_radius = OUTER_DIAMETER / 2
inner_radius = INNER_DIAMETER / 2
rib_length = outer_radius - inner_radius - RIB_LENGTH_OFFSET
slot_radius = outer_radius - SLOT_LENGTH / 2 - 2.0

base = s3d.extrude("base", s3d.circle(OUTER_DIAMETER), PLATE_THICKNESS)
s3d.hole(base, INNER_DIAMETER)
slot = s3d.box("slot", SLOT_LENGTH, SLOT_WIDTH, SLOT_DEPTH + PLATE_THICKNESS)
slots = s3d.at(slot, on=[s3d.Frame((slot_radius, 0, -PLATE_THICKNESS)), s3d.Frame((0, slot_radius, -PLATE_THICKNESS)), s3d.Frame((-slot_radius, 0, -PLATE_THICKNESS)), s3d.Frame((0, -slot_radius, -PLATE_THICKNESS))])
s3d.cut(base, slots)
rib_center = inner_radius + rib_length / 2
rib_x = s3d.at(s3d.box("rib_x", rib_length, RIB_WIDTH, PLATE_THICKNESS), x=rib_center)
rib_y = s3d.at(s3d.box("rib_y", RIB_WIDTH, rib_length, PLATE_THICKNESS), y=rib_center)
s3d.join(base, rib_x, rib_y)
s3d.hole(base, COUNTERSINK_DEPTH, on=s3d.ring(COUNTERSINK_COUNT, COUNTERSINK_RADIUS), csk=(COUNTERSINK_DIAMETER, COUNTERSINK_ANGLE))
s3d.chamfer(base, EDGE_CHAMFER, angle=45.0)