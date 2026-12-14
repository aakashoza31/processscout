import sand3d as s3d

OUTER_DIAMETER = 80.0
PLATE_THICKNESS = 5.0
INNER_DIAMETER = 20.0
DOME_HEIGHT = 2.0
FACET_COUNT = 6
FILLET_RADIUS = 0.1
BOSS_RADIUS = 2.0
BOSS_HEIGHT = 1.0
SLOT_WIDTH = 1.0
SLOT_CLEARANCE = 0.5

plate = s3d.cylinder("Solid", OUTER_DIAMETER, PLATE_THICKNESS)
s3d.hole(plate, INNER_DIAMETER, depth=PLATE_THICKNESS)
dome_radius = INNER_DIAMETER / 2 + 5.0
dome = s3d.at(s3d.dome("Dome", dome_radius * 2, DOME_HEIGHT), z=PLATE_THICKNESS)
s3d.join(plate, dome)
bosses = s3d.at(s3d.cylinder("Boss", BOSS_RADIUS * 2, BOSS_HEIGHT), on=s3d.ring(4, OUTER_DIAMETER / 2 - BOSS_RADIUS), z=PLATE_THICKNESS - BOSS_HEIGHT)
s3d.join(plate, bosses)
s3d.soften(plate, FILLET_RADIUS)