import sand3d as s3d
import math

PRISM_BASE = 80
PRISM_HEIGHT = 50
PRISM_LENGTH = 60
POCKET_WIDTH = 30
POCKET_HEIGHT = 25
POCKET_DEPTH = 20
POCKET_OFFSET_X = 20
CHAMFER_DIST = 2
HOLE_DIAMETER = 8
HOLE_OFFSET_Y = 10
RIB_THICKNESS = 5
RIB_HEIGHT = 30
RIB_OFFSET_Y = -10

prism = s3d.extrude("triangular prism", s3d.poly([(-PRISM_BASE / 2, -PRISM_HEIGHT / 2), (PRISM_BASE / 2, -PRISM_HEIGHT / 2), (0, PRISM_HEIGHT / 2)]), PRISM_LENGTH)
s3d.chamfer(prism, CHAMFER_DIST)
pocket = s3d.box("pocket cutter", POCKET_WIDTH, POCKET_DEPTH + 2 * CHAMFER_DIST, POCKET_HEIGHT)
pocket = s3d.at(pocket, x=POCKET_OFFSET_X, y=-PRISM_HEIGHT / 2 + POCKET_DEPTH / 2, z=(PRISM_LENGTH - POCKET_HEIGHT) / 2)
s3d.cut(prism, pocket)
rib = s3d.box("rib relief cutter", RIB_THICKNESS + 2 * CHAMFER_DIST, RIB_HEIGHT, RIB_THICKNESS)
rib = s3d.at(rib, x=-PRISM_BASE / 4, y=0, z=(PRISM_LENGTH + RIB_OFFSET_Y - RIB_THICKNESS) / 2, rz=-math.degrees(math.atan2(PRISM_HEIGHT, PRISM_BASE / 2)))
s3d.cut(prism, rib)
s3d.hole(prism, HOLE_DIAMETER, on=[(0, -PRISM_HEIGHT / 2 + HOLE_OFFSET_Y), (0, -PRISM_HEIGHT / 2 - HOLE_OFFSET_Y)])