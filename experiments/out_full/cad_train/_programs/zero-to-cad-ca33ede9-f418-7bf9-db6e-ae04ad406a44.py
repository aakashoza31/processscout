import sand3d as s3d
import math
COUPLER_LENGTH = 80.0
COUPLER_WIDTH = 50.0
COUPLER_THICKNESS = 10.0
CORNER_FILLET = 4.0
BOSS_FLAT_TO_FLAT = 30.0
BOSS_HEIGHT = 20.0
BOSS_FILLET = 2.0
HOLE_DIAMETER = 8.0
HOLE_OFFSET = 20.0
RIB_THICKNESS = 4.0
RIB_HEIGHT = 5.0
RIB_SPACING = 30.0
RIB_LENGTH = COUPLER_LENGTH - 10.0
BOSS_RADIUS = BOSS_FLAT_TO_FLAT / math.sqrt(3)
plate = s3d.extrude("Coupler", s3d.rect(COUPLER_WIDTH, COUPLER_LENGTH, r=CORNER_FILLET), COUPLER_THICKNESS)
boss = s3d.at(s3d.extrude("Boss", s3d.polygon(6, 2 * BOSS_RADIUS), BOSS_HEIGHT), z=COUPLER_THICKNESS)
s3d.fillet(boss, BOSS_FILLET, edges="side")
s3d.join(plate, boss)
ribs = s3d.at(s3d.extrude("Rib", s3d.rect(RIB_THICKNESS, RIB_LENGTH, r=0.5), RIB_HEIGHT), on=s3d.grid(2, 1, RIB_SPACING), z=-RIB_HEIGHT)
s3d.join(plate, ribs)
s3d.hole(plate, HOLE_DIAMETER, on=[(-HOLE_OFFSET, 0), (HOLE_OFFSET, 0)])