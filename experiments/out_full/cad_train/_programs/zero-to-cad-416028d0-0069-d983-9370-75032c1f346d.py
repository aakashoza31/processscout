import sand3d as s3d
import math

OUTER_SIDE = 50.0
WALL_THICKNESS = 2.0
LENGTH = 80.0
CHAMFER_DIST = 1.0
SCREW_DIAMETER = 5.0
RIB_HEIGHT = 5.0
RIB_WIDTH = 30.0
RIB_THICKNESS = 3.0
HOLE_SPACING_X = 15.0
HOLE_SPACING_Y = 20.0

INNER_SIDE = OUTER_SIDE - 2 * WALL_THICKNESS
INNER_CHAMFER = CHAMFER_DIST - (math.sqrt(2) - 1) * WALL_THICKNESS

outer = s3d.extrude("Tube", s3d.rect(OUTER_SIDE, OUTER_SIDE, chamfer=CHAMFER_DIST), LENGTH)
cavity = s3d.at(s3d.extrude("Cavity", s3d.rect(INNER_SIDE, INNER_SIDE, chamfer=INNER_CHAMFER), LENGTH - 2 * WALL_THICKNESS), z=WALL_THICKNESS)
s3d.cut(outer, cavity)
rib = s3d.at(s3d.box("Rib", RIB_WIDTH, RIB_THICKNESS, RIB_HEIGHT), z=LENGTH)
s3d.join(outer, rib)

side_holes = [
    s3d.Frame((0, -LENGTH / 2 + HOLE_SPACING_X, -RIB_WIDTH / 2 + HOLE_SPACING_Y), normal=(1, 0, 0), up=(0, 0, 1)),
    s3d.Frame((0, -LENGTH / 2 + HOLE_SPACING_X, 0), normal=(1, 0, 0), up=(0, 0, 1)),
    s3d.Frame((0, -LENGTH / 2 + HOLE_SPACING_X, RIB_WIDTH / 2 - HOLE_SPACING_Y), normal=(1, 0, 0), up=(0, 0, 1)),
    s3d.Frame((0, 0, 0), normal=(1, 0, 0), up=(0, 0, 1)),
    s3d.Frame((0, LENGTH / 2 - HOLE_SPACING_X, -RIB_WIDTH / 2 + HOLE_SPACING_Y), normal=(1, 0, 0), up=(0, 0, 1)),
    s3d.Frame((0, LENGTH / 2 - HOLE_SPACING_X, 0), normal=(1, 0, 0), up=(0, 0, 1)),
    s3d.Frame((0, LENGTH / 2 - HOLE_SPACING_X, RIB_WIDTH / 2 - HOLE_SPACING_Y), normal=(1, 0, 0), up=(0, 0, 1)),
]
s3d.hole(outer, SCREW_DIAMETER, on=side_holes)