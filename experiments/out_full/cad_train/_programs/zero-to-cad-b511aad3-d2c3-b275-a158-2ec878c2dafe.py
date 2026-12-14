import sand3d as s3d
OUTER_DIAMETER = 80.0
INNER_DIAMETER = 30.0
THICKNESS = 10.0
GROOVE_WIDTH = 2.0
GROOVE_DEPTH = 1.5
FILLET_RADIUS = 3.0
BLIND_HOLE_DIA = 5.0
BLIND_HOLE_DEPTH = 6.0
HOLE_ANGLE = 45.0
HOLE_RADIUS = OUTER_DIAMETER / 2 - 10.0
RIB_WIDTH = 6.0
RIB_HEIGHT = 8.0
RIB_COUNT = 4
BOSS_DIA = 10.0
BOSS_HEIGHT = 4.0
plate = s3d.cylinder("Part", OUTER_DIAMETER, THICKNESS)
s3d.hole(plate, INNER_DIAMETER, cbore=(INNER_DIAMETER + 2 * GROOVE_WIDTH, GROOVE_DEPTH))
s3d.pocket(plate, s3d.rect(RIB_WIDTH, RIB_HEIGHT), depth=RIB_HEIGHT, on=s3d.ring(RIB_COUNT, HOLE_RADIUS).move(z=THICKNESS))
boss_radius = BOSS_DIA / 2
boss_fillet_center_radius = boss_radius - FILLET_RADIUS
boss_fillet_start_z = THICKNESS + BOSS_HEIGHT - FILLET_RADIUS
boss = s3d.revolve("Boss", s3d.poly([(0, THICKNESS), (boss_radius, THICKNESS), (boss_radius, boss_fillet_start_z), s3d.tangent_arc((boss_fillet_center_radius, THICKNESS + BOSS_HEIGHT)), (0, THICKNESS + BOSS_HEIGHT)]))
s3d.join(plate, boss)
s3d.hole(plate, BLIND_HOLE_DIA, depth=BLIND_HOLE_DEPTH, on=s3d.ring(2, HOLE_RADIUS, start=-HOLE_ANGLE, angle=2 * HOLE_ANGLE).move(z=THICKNESS + BOSS_HEIGHT))