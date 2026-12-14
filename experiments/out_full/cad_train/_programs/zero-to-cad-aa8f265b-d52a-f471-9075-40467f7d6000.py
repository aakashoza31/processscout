import sand3d as s3d
LEAF_LENGTH = 80.0
LEAF_WIDTH = 30.0
LEAF_THICKNESS = 6.0
HINGE_PIN_DIAMETER = 5.0
HINGE_PIN_DEPTH = 8.0
SOCKET_WIDTH = 20.0
SOCKET_DEPTH = 12.0
SOCKET_HEIGHT = 4.0
SOCKET_CHAMFER = 0.5
BOSS_RADIUS = 8.0
BOSS_HEIGHT = 10.0
KNURL_RIB_WIDTH = 1.0
KNURL_RIB_HEIGHT = 1.5
KNURL_COUNT = 12
EDGE_FILLET = 1.0
EDGE_CHAMFER = 0.8
leaf = s3d.extrude("hinge leaf", s3d.poly([(-40.0, -19.76), (40.0, -19.76), (40.0, 10.0), (30.0, 10.0), (35.0, 19.76), (25.0, 10.0), (-40.0, 10.0)]), LEAF_THICKNESS)
boss = s3d.at(s3d.cylinder("boss", 2 * BOSS_RADIUS, BOSS_HEIGHT), x=0, y=10)
s3d.join(leaf, boss)
ribs = s3d.at(s3d.extrude("knurl rib", s3d.rect(KNURL_RIB_WIDTH, KNURL_RIB_HEIGHT), BOSS_HEIGHT), on=s3d.ring(KNURL_COUNT, BOSS_RADIUS), z=0)
s3d.join(leaf, ribs)