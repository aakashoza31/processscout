import sand3d as s3d

FLANGE_OUTER_RADIUS = 45.0
FLANGE_INNER_RADIUS = 30.0
FLANGE_THICKNESS = 8.0
BOSS_RADIUS = 12.0
BOSS_HEIGHT = 12.0
BOSS_OVERLAP = 0.5
SPOKE_COUNT = 4
SPOKE_WIDTH = 4.0
SPOKE_OVERLAP = 0.5
HOLE_DIAMETER = 6.0
COUNTERBORE_DIAMETER = 12.0
COUNTERBORE_DEPTH = 3.0
SLOT_WIDTH = 12.0
SLOT_DEPTH = 5.0

flange = s3d.tube("flange", 2 * FLANGE_OUTER_RADIUS, 2 * FLANGE_INNER_RADIUS, FLANGE_THICKNESS)
boss = s3d.at(s3d.cylinder("boss", 2 * BOSS_RADIUS, BOSS_HEIGHT), z=-BOSS_OVERLAP)
s3d.join(flange, boss)
spoke_start = BOSS_RADIUS - SPOKE_OVERLAP
spoke_end = FLANGE_INNER_RADIUS + SPOKE_OVERLAP
spoke_length = spoke_end - spoke_start
spoke_center = spoke_start + spoke_length / 2
spoke = s3d.at(s3d.box("spoke", spoke_length, SPOKE_WIDTH, FLANGE_THICKNESS), x=spoke_center)
spokes = s3d.at(spoke, on=s3d.ring(SPOKE_COUNT, 0))
s3d.join(flange, spokes)
hole_radius = (FLANGE_INNER_RADIUS + FLANGE_OUTER_RADIUS) / 2
hole_frames = s3d.ring(3, hole_radius)
s3d.hole(flange, HOLE_DIAMETER, cbore=(COUNTERBORE_DIAMETER, COUNTERBORE_DEPTH), on=hole_frames)
slot = s3d.at(s3d.box("slot", SLOT_DEPTH, SLOT_WIDTH, FLANGE_THICKNESS), x=FLANGE_OUTER_RADIUS - SLOT_DEPTH / 2)
s3d.cut(flange, slot)