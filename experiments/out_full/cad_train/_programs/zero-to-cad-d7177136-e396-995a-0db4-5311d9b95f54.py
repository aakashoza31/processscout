import sand3d as s3d
import math
NUT_FLAT = 60.0
NUT_THICK = 10.0
CHAMFER_DIST = 1.0
HOLE_DIA = 10.0
radius = NUT_FLAT / math.sqrt(3)
# A point-defined outline keeps the three straight sides and the bowed opposite side.
profile = s3d.poly([
    (radius * math.cos(math.radians(-30)), radius * math.sin(math.radians(-30))),
    (radius * math.cos(math.radians(30)), radius * math.sin(math.radians(30))),
    (radius * math.cos(math.radians(90)), radius * math.sin(math.radians(90))),
    (radius * math.cos(math.radians(150)), radius * math.sin(math.radians(150))),
    (radius * math.cos(math.radians(210)), radius * math.sin(math.radians(210))),
    (radius * math.cos(math.radians(270)), radius * math.sin(math.radians(270))),
], fillet=0)
nut = s3d.extrude("Nut", profile, NUT_THICK)
s3d.chamfer(nut, CHAMFER_DIST, edges="top")
s3d.hole(nut, HOLE_DIA)
