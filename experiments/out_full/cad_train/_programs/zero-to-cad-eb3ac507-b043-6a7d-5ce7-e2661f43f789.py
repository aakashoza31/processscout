import sand3d as s3d

BASE_DIAMETER = 80.0
BASE_THICKNESS = 5.0
CHAMFER_DIST = 0.5
POCKET_WIDTH = 30.0
POCKET_LENGTH = 20.0
POCKET_DEPTH = 3.0
OUTER_HEX_RADIUS = 30.0
INNER_HEX_RADIUS = 20.0
RAISE_HEIGHT = 8.0
BOSS_RADIUS = 5.0
BOSS_HEIGHT = 4.0
HOLE_RADIUS = 2.0
HOLE_CIRCLE_RADIUS = 35.0
NUMBER_OF_HOLES = 19

base = s3d.cylinder("Base", BASE_DIAMETER, BASE_THICKNESS)
pocket = s3d.at(s3d.extrude("Pocket cutter", s3d.rect(POCKET_WIDTH, POCKET_LENGTH, chamfer=CHAMFER_DIST), POCKET_DEPTH), z=BASE_THICKNESS-POCKET_DEPTH)
s3d.cut(base, pocket)
outer = s3d.extrude("Raised hexagon", s3d.polygon(6, OUTER_HEX_RADIUS), RAISE_HEIGHT)
inner = s3d.extrude("Inner hex cutter", s3d.polygon(6, INNER_HEX_RADIUS), RAISE_HEIGHT)
hex_ring = s3d.cut(outer, inner)
hex_ring = s3d.at(hex_ring, z=BASE_THICKNESS)
s3d.join(base, hex_ring)
boss = s3d.at(s3d.cylinder("Boss", BOSS_RADIUS*2, BOSS_HEIGHT), z=BASE_THICKNESS+RAISE_HEIGHT)
s3d.join(base, boss)
s3d.hole(base, HOLE_RADIUS*2, on=s3d.ring(NUMBER_OF_HOLES, HOLE_CIRCLE_RADIUS))