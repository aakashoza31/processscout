import sand3d as s3d

HEX_FLAT = 40.0
LENGTH = 60.0
KEYWAY_WIDTH = 8.0
KEYWAY_DEPTH = 12.0
BOLT_HOLE_DIAMETER = 5.0
BOLT_CIRCLE_RADIUS = HEX_FLAT / 2.0 - 6.0
CHAMFER_SIZE = 1.0
FLANGE_WIDTH = 30.0
FLANGE_THICKNESS = 5.0
CENTRAL_BOSS_DIAMETER = 12.0
CENTRAL_BOSS_HEIGHT = LENGTH * 0.4
HEX_RADIUS = HEX_FLAT / 2.0
POLYGON_RADIUS = HEX_RADIUS / 2.0
CUTTER_EXTRA_DEPTH = CHAMFER_SIZE * 2.0

body = s3d.extrude("HexBody", s3d.polygon(6, POLYGON_RADIUS * 2), LENGTH)
keyway_center_x = HEX_FLAT / 2.0 - KEYWAY_DEPTH / 2.0
keyway = s3d.at(s3d.box("KeywayCutter", KEYWAY_DEPTH, KEYWAY_WIDTH, LENGTH + CUTTER_EXTRA_DEPTH * 2), x=keyway_center_x, z=-CUTTER_EXTRA_DEPTH)
s3d.cut(body, keyway)
flange_cut = s3d.at(s3d.box("FlangeCutter", FLANGE_WIDTH, FLANGE_WIDTH, CUTTER_EXTRA_DEPTH + FLANGE_THICKNESS), z=LENGTH - FLANGE_THICKNESS)
s3d.cut(body, flange_cut)
boss = s3d.cylinder("CentralBoss", CENTRAL_BOSS_DIAMETER, CENTRAL_BOSS_HEIGHT)
s3d.join(body, boss)
s3d.chamfer(body, CHAMFER_SIZE, angle=1, edges="all")