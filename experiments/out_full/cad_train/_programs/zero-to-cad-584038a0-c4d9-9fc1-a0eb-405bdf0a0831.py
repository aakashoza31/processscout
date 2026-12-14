import sand3d as s3d
import math

FLANGE_RADIUS = 35
HUB_RADIUS = 15
HUB_LENGTH = 20
FLANGE_THICKNESS = 5
BOSS_RADIUS = 8
BOSS_HEIGHT = 12
HOLE_PITCH_RADIUS = 22
HOLE_DIAMETER = 5
COUNTERBORE_DIAMETER = 10
COUNTERBORE_DEPTH = 4
FILLET_RADIUS = 1

profile = s3d.poly([(0, 0), (FLANGE_RADIUS, 0), (FLANGE_RADIUS, HUB_LENGTH + FLANGE_THICKNESS), (HUB_RADIUS, HUB_LENGTH + FLANGE_THICKNESS), s3d.arc(center=(HUB_RADIUS / 2, HUB_LENGTH + FLANGE_THICKNESS / 2), r=math.sqrt(HUB_RADIUS ** 2 + FLANGE_THICKNESS ** 2) / 2, start=18.434949, end=-161.565051)])
solid = s3d.revolve("Flanged hub", profile)
boss = s3d.at(s3d.cylinder("Boss", 2 * BOSS_RADIUS, BOSS_HEIGHT), z=HUB_LENGTH)
s3d.join(solid, boss)
s3d.hole(solid, HOLE_DIAMETER, depth=10.5, on=s3d.ring(4, HOLE_PITCH_RADIUS))
s3d.hole(solid, HOLE_DIAMETER, cbore=(COUNTERBORE_DIAMETER, 6), depth=10.5, on=s3d.ring(4, HOLE_PITCH_RADIUS))
s3d.fillet(solid, FILLET_RADIUS, edges="top")