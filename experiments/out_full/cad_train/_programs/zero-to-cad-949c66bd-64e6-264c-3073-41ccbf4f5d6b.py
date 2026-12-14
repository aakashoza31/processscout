import sand3d as s3d

INNER_DIAMETER = 10.8
OUTER_DIAMETER = 30.0
COLLAR_LENGTH = 12.0
HOLE_DIAMETER = 3.2
CHAMFER_DISTANCE = 0.4
WEIGHT_RELIEF_WIDTH = 4.0
WEIGHT_RELIEF_DEPTH = 2.0
INNER_BOSS_EXTRA = 1.0
INNER_BOSS_HEIGHT = 2.0

inner_radius = INNER_DIAMETER / 2
outer_radius = OUTER_DIAMETER / 2
collar = s3d.revolve("Collar", [
    (inner_radius, 0),
    (outer_radius, 0),
    (outer_radius, COLLAR_LENGTH - CHAMFER_DISTANCE),
    (outer_radius - CHAMFER_DISTANCE, COLLAR_LENGTH),
    (inner_radius + CHAMFER_DISTANCE, COLLAR_LENGTH),
    (inner_radius, COLLAR_LENGTH - CHAMFER_DISTANCE),
])
relief = s3d.at(s3d.box("WeightRelief", WEIGHT_RELIEF_DEPTH, WEIGHT_RELIEF_WIDTH, COLLAR_LENGTH), x=outer_radius - WEIGHT_RELIEF_DEPTH / 2)
collar = s3d.cut(collar, relief)
s3d.hole(collar, HOLE_DIAMETER, on=s3d.ring(3, outer_radius))
boss = s3d.at(s3d.cylinder("InternalBoss", INNER_DIAMETER + 2 * INNER_BOSS_EXTRA, INNER_BOSS_HEIGHT), z=COLLAR_LENGTH / 2)
collar = s3d.join(collar, boss)