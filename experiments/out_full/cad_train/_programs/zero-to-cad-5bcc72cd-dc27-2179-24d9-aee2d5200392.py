import sand3d as s3d
import math

OUTER_DIAMETER = 80
PLATE_THICKNESS = 10
FILLET_RADIUS = 2
INNER_POCKET_DIAMETER = 30
POCKET_DEPTH = 6
HOLE_DIAMETER = 5
HOLE_PATTERN_COUNT = 6
HOLE_CENTER_RADIUS = OUTER_DIAMETER / 2 - 15
RIB_LENGTH = 20
RIB_WIDTH = 6
RIB_HEIGHT = 4
RIB_OFFSET = OUTER_DIAMETER / 4
BOSS_DIAMETER = 15
BOSS_HEIGHT = 5
COUNTERBORE_DIAMETER = 8
COUNTERBORE_DEPTH = 4

plate = s3d.extrude("plate", s3d.circle(OUTER_DIAMETER), PLATE_THICKNESS)
s3d.fillet(plate, FILLET_RADIUS, edges="top")
s3d.pocket(plate, s3d.circle(INNER_POCKET_DIAMETER), depth=POCKET_DEPTH, on=plate.face("top"))
s3d.hole(plate, HOLE_DIAMETER, on=s3d.ring(HOLE_PATTERN_COUNT, HOLE_CENTER_RADIUS))

rib = s3d.extrude("rib", s3d.rect(RIB_LENGTH, RIB_WIDTH), RIB_HEIGHT)
ribs = s3d.at(rib, on=s3d.grid(2, 2, 2 * RIB_OFFSET, 2 * RIB_OFFSET), z=PLATE_THICKNESS)
s3d.join(plate, ribs)

boss = s3d.cylinder("boss", BOSS_DIAMETER, BOSS_HEIGHT)
boss = s3d.at(boss, z=PLATE_THICKNESS)
s3d.hole(boss, COUNTERBORE_DIAMETER, depth=COUNTERBORE_DEPTH, on=(0, 0))
s3d.join(plate, boss)