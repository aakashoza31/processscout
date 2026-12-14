import sand3d as s3d

BODY_DIAMETER = 80.0
BODY_HEIGHT = 30.0
WALL_THICKNESS = 5.0
RIB_HEIGHT = 15.0
RIB_WIDTH = 4.0
RIB_COUNT = 6
VENT_HOLE_DIAMETER = 5.0
VENT_HOLE_COUNT = 12
VENT_HOLE_OFFSET = 2.0
CHAMFER_DISTANCE = 1.5

inner_radius = (BODY_DIAMETER - 2 * WALL_THICKNESS) / 2.0
outer_radius = inner_radius + WALL_THICKNESS
vent_hole_center_radius = outer_radius - VENT_HOLE_OFFSET - VENT_HOLE_DIAMETER / 2.0
cutter_extra_depth = 2.0

base = s3d.cylinder("base", BODY_DIAMETER, BODY_HEIGHT)
s3d.chamfer(base, CHAMFER_DISTANCE)
rib = s3d.tube("rib", 2 * (outer_radius + RIB_WIDTH), 2 * inner_radius, RIB_HEIGHT)
rib = s3d.at(rib, z=BODY_HEIGHT / 2)
s3d.join(base, rib)
s3d.hole(base, VENT_HOLE_DIAMETER, depth=BODY_HEIGHT + cutter_extra_depth, on=s3d.ring(VENT_HOLE_COUNT, vent_hole_center_radius).move(z=BODY_HEIGHT / 2))