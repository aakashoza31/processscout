import sand3d as s3d

PLATE_RADIUS = 20.0
PLATE_THICKNESS = 6.0
HOLE_RADIUS = 1.5
BOLT_CIRCLE_RADIUS = 11.66
BOLT_COUNT = 6
CENTER_BOSS_RADIUS = 4.0
CENTER_BOSS_HEIGHT = 2.0
RIM_INNER_RADIUS = 18.0
RIM_GROOVE_DEPTH = 0.4

plate = s3d.cylinder("plate", PLATE_RADIUS * 2, PLATE_THICKNESS)
s3d.hole(plate, HOLE_RADIUS * 2, on=s3d.ring(BOLT_COUNT, BOLT_CIRCLE_RADIUS))
s3d.hole(plate, HOLE_RADIUS * 2)
boss = s3d.at(s3d.cylinder("boss", CENTER_BOSS_RADIUS * 2, CENTER_BOSS_HEIGHT), z=PLATE_THICKNESS)
s3d.join(plate, boss)
s3d.hole(plate, HOLE_RADIUS * 2)
groove_outer = s3d.at(s3d.cylinder("groove outer", (PLATE_RADIUS - 0.5) * 2, RIM_GROOVE_DEPTH), z=PLATE_THICKNESS - RIM_GROOVE_DEPTH)
groove_inner = s3d.at(s3d.cylinder("groove inner", RIM_INNER_RADIUS * 2, RIM_GROOVE_DEPTH), z=PLATE_THICKNESS - RIM_GROOVE_DEPTH)
s3d.cut(plate, groove_outer)
s3d.join(plate, groove_inner)