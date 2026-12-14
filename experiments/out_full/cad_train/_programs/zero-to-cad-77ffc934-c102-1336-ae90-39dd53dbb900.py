import sand3d as s3d
import math

FLAT_TO_FLAT = 80.0
FLANGE_THICKNESS = 10.0
CENTRAL_HOLE_DIA = 20.0
BOLT_HOLE_DIA = 10.0
BOLT_CIRCLE_DIA = 50.0
CHAMFER_DIST = 2.0
RIB_HEIGHT = 4.0
RIB_LENGTH = 20.0
RIB_THICKNESS = 2.0
BOSS_HEIGHT = 4.0
BOSS_FLAT_TO_FLAT = 30.0
CSK_ANGLE = 82.0

plate = s3d.extrude("Flange", s3d.polygon(6, FLAT_TO_FLAT * 2 / math.sqrt(3)), FLANGE_THICKNESS)
s3d.hole(plate, CENTRAL_HOLE_DIA)
s3d.hole(plate, BOLT_HOLE_DIA, on=s3d.ring(6, BOLT_CIRCLE_DIA / 2), csk=(BOLT_HOLE_DIA * 2, CSK_ANGLE))
pocket_tool = s3d.extrude("RibPocket", s3d.rect(RIB_LENGTH, RIB_THICKNESS), RIB_HEIGHT)
s3d.cut(plate, s3d.at(pocket_tool, on=s3d.ring(3, BOLT_CIRCLE_DIA / 4)))
boss = s3d.extrude("Boss", s3d.polygon(6, BOSS_FLAT_TO_FLAT * 2 / math.sqrt(3)), BOSS_HEIGHT, on=plate.face("top"), taper=CHAMFER_DIST)
s3d.join(plate, boss)
