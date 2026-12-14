import sand3d as s3d
import math

FLANGE_WIDTH = 80
FLANGE_HEIGHT = 60
FLANGE_THICKNESS = 8
SLOT_WIDTH = 30
SLOT_HEIGHT = 20
HOLE_DIA = 8
CSK_DIA = 13
CSK_ANGLE = 82
HOLE_SPACING = 30

flange = s3d.extrude("flange", s3d.rect(FLANGE_WIDTH, FLANGE_HEIGHT), FLANGE_THICKNESS)
s3d.hole(flange, HOLE_DIA, on=[(-HOLE_SPACING / 2, 0), (HOLE_SPACING / 2, 0), (0, 0)], csk=(CSK_DIA, CSK_ANGLE))
s3d.pocket(flange, s3d.rect(SLOT_WIDTH, SLOT_HEIGHT), depth=FLANGE_THICKNESS, on=flange.face("top"))