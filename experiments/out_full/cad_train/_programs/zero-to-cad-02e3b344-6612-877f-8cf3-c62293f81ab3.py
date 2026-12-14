import sand3d as s3d

OVERALL_DIAMETER = 80.0
THICKNESS = 5.0
BOSS_RADIUS = 10.0
BOSS_HEIGHT = 5.0
VENT_SQUARE_SIZE = 6.0
VENT_COUNT = 12
INNER_RING_RADIUS = OVERALL_DIAMETER * 0.25
OUTER_RING_RADIUS = OVERALL_DIAMETER * 0.4

plate = s3d.cylinder("Plate", OVERALL_DIAMETER, THICKNESS)
vent_cutter = s3d.extrude("Vent cutter", s3d.rect(VENT_SQUARE_SIZE, VENT_SQUARE_SIZE), THICKNESS + 2.0)
inner_vents = s3d.at(s3d.copy(vent_cutter), z=-1.0, on=s3d.ring(VENT_COUNT, INNER_RING_RADIUS))
outer_vents = s3d.at(vent_cutter, z=-1.0, on=s3d.ring(VENT_COUNT, OUTER_RING_RADIUS))
s3d.cut(plate, inner_vents, outer_vents)