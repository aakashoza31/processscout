import sand3d as s3d
import math

OUTER_RADIUS = 35
OUTER_DIAMETER = OUTER_RADIUS * 2
THICKNESS = 12
CHAMFER_DIST = 2
BOSS_RADIUS = 10
BOSS_DEPTH = 3
HOLE_DIA = 5
RIB_WIDTH = 3
RIB_LENGTH = 20
RIB_HEIGHT = 4

plate = s3d.extrude("PentagonalPlate", s3d.polygon(5, OUTER_DIAMETER), THICKNESS)
plate = s3d.at(plate, rz=18)
s3d.chamfer(plate, CHAMFER_DIST, angle=1)
s3d.hole(plate, BOSS_RADIUS * 2, depth=BOSS_DEPTH, on=plate.face("top"))
s3d.hole(plate, HOLE_DIA, on=s3d.ring(5, OUTER_RADIUS, start=18))

def radial_rib(angle, z):
    rib = s3d.extrude("RadialRib", s3d.rect(RIB_WIDTH, RIB_LENGTH), RIB_HEIGHT)
    return s3d.at(rib, z=z, rz=angle)

s3d.join(plate, radial_rib(0, THICKNESS), radial_rib(72, THICKNESS + RIB_HEIGHT), radial_rib(144, THICKNESS + 2 * RIB_HEIGHT))