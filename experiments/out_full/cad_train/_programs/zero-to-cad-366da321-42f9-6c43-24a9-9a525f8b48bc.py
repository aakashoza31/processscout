import sand3d as s3d
import math

BASE_WIDTH = 80.0
BASE_DEPTH = 60.0
BASE_THICKNESS = 10.0
TOP_WIDTH = 40.0
TOP_DEPTH = 30.0
TOTAL_HEIGHT = 60.0
SECTIONS = 5
CHAMFER_DIST = 1.0
SCREW_DIA = 5.0
SCREW_OFFSET_X = 20.0
SCREW_OFFSET_Y = 0.0
SCREW_DEPTH = TOTAL_HEIGHT + BASE_THICKNESS + 5.0
RIB_WIDTH = 5.0
RIB_LENGTH = TOTAL_HEIGHT + BASE_THICKNESS
RIB_HEIGHT = 3.0
RIB_CENTER_X = -BASE_WIDTH / 2 + 5

body = s3d.loft("TaperedBody",
    s3d.at(s3d.rect(BASE_WIDTH, BASE_DEPTH), z=0),
    s3d.at(s3d.rect(BASE_WIDTH, BASE_DEPTH), z=BASE_THICKNESS),
    s3d.at(s3d.rect(72.0, 54.0), z=22.0),
    s3d.at(s3d.rect(64.0, 48.0), z=34.0),
    s3d.at(s3d.rect(56.0, 42.0), z=46.0),
    s3d.at(s3d.rect(48.0, 36.0), z=58.0),
    s3d.at(s3d.rect(TOP_WIDTH, TOP_DEPTH), z=70.0))
s3d.chamfer(body, CHAMFER_DIST, angle=45)
rib = s3d.at(s3d.box("ReinforcementRib", RIB_WIDTH, RIB_LENGTH, RIB_HEIGHT), x=RIB_CENTER_X)
s3d.join(body, rib)
s3d.hole(body, SCREW_DIA, on=(SCREW_OFFSET_X, SCREW_OFFSET_Y))