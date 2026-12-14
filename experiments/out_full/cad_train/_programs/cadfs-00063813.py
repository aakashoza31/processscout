import sand3d as s3d
import math

OUTER_DIAMETER = 381.0
ONE_SIDED_LENGTH = 762.0
SQUARE_SIDE = 203.2
POCKET_DEPTH = 76.2
DRAFT_ANGLE = 1.0

body = s3d.at(s3d.cylinder("CylindricalBody", OUTER_DIAMETER, ONE_SIDED_LENGTH * 2), z=-ONE_SIDED_LENGTH)
pocket = s3d.extrude("DraftedSquarePocket", s3d.rect(SQUARE_SIDE, SQUARE_SIDE), POCKET_DEPTH, taper=DRAFT_ANGLE)
pocket = s3d.at(pocket, z=ONE_SIDED_LENGTH - POCKET_DEPTH)
s3d.cut(body, pocket)