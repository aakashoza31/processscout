import sand3d as s3d
import math
OUTER_FLAT = 80.0
THICKNESS = 8.0
CENTRAL_HOLE_DIA = 12.0
PATTERN_HOLE_DIA = 6.0
PATTERN_RADIUS = 25.0
CHAMFER_DIST = 1.0
FILLET_RAD = 2.0
BOSS_DIA = 18.0
BOSS_HEIGHT = 4.0
RIB_WIDTH = 3.0
RIB_LENGTH = 20.0
RIB_HEIGHT = 2.0
RIB_CENTER_RADIUS = OUTER_FLAT / 2 - RIB_WIDTH
POCKET_WIDTH = 20.0
POCKET_LENGTH = 30.0
POCKET_DEPTH = 2.0
OUTER_DIAMETER = 2 * OUTER_FLAT / math.sqrt(3)
plate = s3d.extrude("Plate", s3d.polygon(6, OUTER_DIAMETER), THICKNESS)
s3d.chamfer(plate, CHAMFER_DIST, edges="top")
s3d.hole(plate, CENTRAL_HOLE_DIA)
s3d.hole(plate, PATTERN_HOLE_DIA, on=s3d.ring(6, PATTERN_RADIUS))
boss = s3d.at(s3d.cylinder("Underside boss", BOSS_DIA, BOSS_HEIGHT), z=-BOSS_HEIGHT)
s3d.join(plate, boss)
rib = s3d.extrude("Top rib", s3d.rect(RIB_WIDTH, RIB_LENGTH), RIB_HEIGHT)
s3d.join(plate, s3d.at(s3d.copy(rib), x=RIB_CENTER_RADIUS, z=THICKNESS))
s3d.join(plate, s3d.at(s3d.copy(rib), x=-RIB_CENTER_RADIUS, z=THICKNESS))
s3d.join(plate, s3d.at(s3d.copy(rib), y=RIB_CENTER_RADIUS, z=THICKNESS))
s3d.join(plate, s3d.at(rib, y=-RIB_CENTER_RADIUS, z=THICKNESS))