import sand3d as s3d
import math

HEX_FLAT_DISTANCE = 30.0
NUT_THICKNESS = 12.0
CORNER_CHAMFER = 1.0
TAP_DIAMETER = 8.0

radius = HEX_FLAT_DISTANCE / math.sqrt(3)
profile = s3d.poly([
    (radius, 0),
    (radius / 2, HEX_FLAT_DISTANCE / 2),
    s3d.arc(center=(0, 0), r=radius, start=120, end=180),
    (-radius / 2, -HEX_FLAT_DISTANCE / 2),
    (radius / 2, -HEX_FLAT_DISTANCE / 2),
])
nut = s3d.extrude("Nut", profile, NUT_THICKNESS)
s3d.chamfer(nut, CORNER_CHAMFER, edges="top")
s3d.hole(nut, TAP_DIAMETER)