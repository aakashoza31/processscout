import sand3d as s3d
import math

BASE_WIDTH = 80.0
BASE_HEIGHT = 30.0
OFFSET = 12.0
SPACER_LENGTH = 60.0
CHAMFER = 2.0
HOLE_DIAMETER = 8.0
RIB_WIDTH = 20.0
RIB_HEIGHT = 15.0
RIB_THICKNESS = 4.0
POCKET_WIDTH = 25.0
POCKET_HEIGHT = 12.0
POCKET_DEPTH = 5.0

TAPER_ANGLE = math.degrees(math.atan(OFFSET / SPACER_LENGTH))
POCKET_CUTTER_DEPTH = POCKET_DEPTH + CHAMFER + HOLE_DIAMETER
spacer = s3d.extrude("spacer", s3d.rect(BASE_WIDTH, BASE_HEIGHT), SPACER_LENGTH, taper=TAPER_ANGLE)
s3d.chamfer(spacer, CHAMFER)
s3d.hole(spacer, HOLE_DIAMETER)
pocket_tool = s3d.box("pocket_tool", POCKET_WIDTH, POCKET_CUTTER_DEPTH, POCKET_HEIGHT)
pocket_tool = s3d.at(pocket_tool, y=BASE_HEIGHT / 2 - POCKET_CUTTER_DEPTH / 2, z=SPACER_LENGTH / 2 - POCKET_HEIGHT / 2)
s3d.cut(spacer, pocket_tool)
rib = s3d.box("rib", RIB_WIDTH, RIB_HEIGHT, RIB_THICKNESS)
rib = s3d.at(rib, z=SPACER_LENGTH)
s3d.join(spacer, rib)