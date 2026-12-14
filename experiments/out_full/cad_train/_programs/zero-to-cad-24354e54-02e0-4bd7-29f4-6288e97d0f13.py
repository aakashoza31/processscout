import sand3d as s3d
import math

BODY_LENGTH = 80
BODY_WIDTH = 30
BODY_HEIGHT = 12
FLANGE_WIDTH = 45
FLANGE_HEIGHT = 8
FLANGE_BEVEL = 1.5
SPLINE_WIDTH = 6
SPLINE_HEIGHT = 5
KEYWAY_WIDTH = 5
KEYWAY_DEPTH = 4
KEYWAY_LENGTH = 60
RIB_WIDTH = 4
RIB_DEPTH = 2
POCKET_WIDTH = 20
POCKET_LENGTH = 30
POCKET_DEPTH = 4
CHAMFER_SIZE = 0.5

base = s3d.box("base", BODY_WIDTH, BODY_LENGTH, BODY_HEIGHT)
flange = s3d.at(s3d.box("flange", FLANGE_WIDTH, BODY_LENGTH, FLANGE_HEIGHT), z=BODY_HEIGHT)
s3d.join(base, flange)
ridge = s3d.at(s3d.box("ridge", SPLINE_WIDTH, BODY_LENGTH, SPLINE_HEIGHT), z=BODY_HEIGHT + FLANGE_HEIGHT)
s3d.join(base, ridge)
rib = s3d.at(s3d.box("rib", RIB_DEPTH, RIB_WIDTH, BODY_HEIGHT - 2), x=FLANGE_WIDTH / 2 + RIB_DEPTH / 2, z=BODY_HEIGHT + (FLANGE_HEIGHT - (BODY_HEIGHT - 2)) / 2)
s3d.join(base, rib)
keyway_extra_depth = RIB_DEPTH + KEYWAY_DEPTH
keyway = s3d.at(s3d.box("keyway", keyway_extra_depth, KEYWAY_LENGTH, KEYWAY_WIDTH), x=FLANGE_WIDTH / 2 + RIB_DEPTH - KEYWAY_DEPTH + keyway_extra_depth / 2, z=BODY_HEIGHT + FLANGE_HEIGHT / 2 - KEYWAY_WIDTH / 2)
s3d.cut(base, keyway)
pocket_extra_depth = POCKET_DEPTH + BODY_HEIGHT
pocket = s3d.at(s3d.box("pocket", POCKET_WIDTH, POCKET_LENGTH, pocket_extra_depth), z=0)
s3d.cut(base, pocket)
s3d.chamfer(base, CHAMFER_SIZE, angle=30)