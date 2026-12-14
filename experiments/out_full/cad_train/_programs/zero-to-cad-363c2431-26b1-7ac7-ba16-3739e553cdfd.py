import sand3d as s3d
import math

OVERALL_FLAT_DIA = 80.0
THICKNESS = 5.0
CENTRAL_HOLE_DIA = 20.0
NOTCH_WIDTH = 6.0
NOTCH_DEPTH = 3.0
CHAMFER_DIST = 0.5
RIB_THICKNESS = THICKNESS
RIB_LENGTH_FACTOR = 0.6
OUTER_DIA = OVERALL_FLAT_DIA / math.cos(math.radians(30))
NOTCH_RADIUS = OVERALL_FLAT_DIA / 2 - NOTCH_DEPTH / 2
RIB_LENGTH = OVERALL_FLAT_DIA * RIB_LENGTH_FACTOR

plate = s3d.extrude("plate", s3d.polygon(6, OUTER_DIA), THICKNESS)
s3d.at(plate, rz=90)
s3d.hole(plate, CENTRAL_HOLE_DIA)
notch = s3d.extrude("notch cutter", s3d.rect(NOTCH_WIDTH, NOTCH_DEPTH), NOTCH_DEPTH + 1.0)
notches = s3d.at(notch, on=s3d.ring(6, NOTCH_RADIUS), z=THICKNESS - NOTCH_DEPTH, rz=0)
s3d.cut(plate, notches)
rib = s3d.box("cross ribs", RIB_LENGTH, RIB_THICKNESS, THICKNESS)
ribs = [rib, s3d.at(s3d.copy(rib), rz=90)]
s3d.join(plate, ribs)
s3d.chamfer(plate, CHAMFER_DIST)