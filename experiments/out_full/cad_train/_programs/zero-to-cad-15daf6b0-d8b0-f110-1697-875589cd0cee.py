import sand3d as s3d
import math

WIDTH = 80.0
HEIGHT = 70.0
DEPTH = 12.0
NOTCH_RADIUS = 8.0
NOTCH_CENTER_Z = 20.0
CHAMFER = 1.0
RIB_WIDTH = 2.0
RIB_HEIGHT = 10.0
RIB_DEPTH = 2.0
RIB_SPACING = 10.0
HOLE_DIAMETER = 5.0
HEAD_DIAMETER = 8.5
HEAD_ANGLE = 90.0
HOLE_SPACING_X = 40.0
HOLE_SPACING_Y = 30.0

plate = s3d.at(s3d.box("Wall mount bracket", WIDTH, DEPTH, HEIGHT), y=DEPTH/2, z=HEIGHT/2)
notch = s3d.at(s3d.cylinder("notch cutter", 2*NOTCH_RADIUS, DEPTH+1), y=DEPTH/2, z=NOTCH_CENTER_Z+HEIGHT/2, rx=90)
plate = s3d.cut(plate, notch)
s3d.chamfer(plate, CHAMFER, edges="top")
ribs = s3d.at(s3d.box("rib", RIB_WIDTH, RIB_DEPTH, RIB_HEIGHT), on=s3d.grid(8, 1, RIB_SPACING), y=0, z=HEIGHT/2)
s3d.join(plate, ribs)
face = s3d.Frame((0, DEPTH, HEIGHT/2), normal=(0, -1, 0), up=(0, 0, 1))
holes = s3d.grid(2, 2, HOLE_SPACING_X, HOLE_SPACING_Y, on=face)
s3d.hole(plate, HOLE_DIAMETER, csk=(HEAD_DIAMETER, HEAD_ANGLE), on=holes)
s3d.transform(plate, y=-7, z=-35)
