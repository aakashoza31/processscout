import sand3d as s3d
import math

OUTER_DIAMETER = 80.0
INNER_DIAMETER = 50.0
THICKNESS = 10.0
KEYWAY_WIDTH = 10.0
KEYWAY_DEPTH = 5.0
CHAMFER = 1.0
MOUNT_HOLE_DIA = 5.0
MOUNT_HOLE_COUNT = 4
CENTRAL_BOSS_DIA = 60.0
CENTRAL_BOSS_HEIGHT = 6.0
RIB_WIDTH = 4.0
RIB_HEIGHT = 6.0
RIB_SPACING = 30.0
FILLET_RADIUS = 0.5

ring = s3d.extrude("Ring", s3d.circle(OUTER_DIAMETER), THICKNESS)
s3d.hole(ring, INNER_DIAMETER)
s3d.chamfer(ring, CHAMFER, edges="top bottom", angle=30)
keyway = s3d.at(s3d.box("Keyway", KEYWAY_DEPTH, KEYWAY_WIDTH, THICKNESS), x=OUTER_DIAMETER / 2 - KEYWAY_DEPTH / 2)
s3d.cut(ring, keyway)
boss = s3d.cylinder("Central boss", CENTRAL_BOSS_DIA, CENTRAL_BOSS_HEIGHT)
s3d.join(ring, boss)
holes = s3d.ring(MOUNT_HOLE_COUNT, OUTER_DIAMETER / 2 - 2 * CHAMFER)
s3d.hole(ring, MOUNT_HOLE_DIA, on=holes)
rib = s3d.at(s3d.box("Internal rib", RIB_WIDTH, RIB_HEIGHT, THICKNESS), x=INNER_DIAMETER / 2 + RIB_WIDTH / 2)
ribs = s3d.at(rib, on=s3d.ring(12, 0, angle=360))
s3d.join(ring, ribs)
s3d.chamfer(ring, FILLET_RADIUS, edges="top", angle=30)