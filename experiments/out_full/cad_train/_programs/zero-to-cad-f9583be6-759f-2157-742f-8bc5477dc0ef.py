import sand3d as s3d
import math

OVERALL_FLAT_DISTANCE = 80.0
THICKNESS = 12.0
SLOT_WIDTH = 12.0
SLOT_LENGTH = 40.0
SLOT_DEPTH = 6.0
HOLE_DIAMETER = 6.0
HOLE_DEPTH = 8.0
CENTRAL_BOSS_DIAMETER = 30.0
CENTRAL_BOSS_HEIGHT = 4.0
CHAMFER_SIZE = 1.5

flange = s3d.extrude("Hexagonal flange", s3d.polygon(6, 2 * OVERALL_FLAT_DISTANCE / math.sqrt(3)), THICKNESS)
boss = s3d.cylinder("Central boss", CENTRAL_BOSS_DIAMETER, CENTRAL_BOSS_HEIGHT)
s3d.join(flange, boss)
s3d.pocket(flange, s3d.rect(SLOT_LENGTH, SLOT_WIDTH), depth=SLOT_DEPTH, on=flange.face("top"))
s3d.hole(flange, HOLE_DIAMETER, depth=HOLE_DEPTH, on=s3d.grid(2, 2, 30.0, 30.0).move(z=THICKNESS))
s3d.chamfer(flange, CHAMFER_SIZE, angle=30)
