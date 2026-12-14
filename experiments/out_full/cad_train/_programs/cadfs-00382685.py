import sand3d as s3d
import math

WIDTH = 88.9
HEIGHT = 355.12
THICKNESS = 12.8524
ARC_RADIUS = 44.45
HOLE_DIAMETER = 60.706
ARC_CENTER_Y = 133.11
ARC_START = math.degrees(math.atan2(4.41, ARC_RADIUS))
ARC_END = 180 - ARC_START

plate = s3d.extrude("ParametricPlate", s3d.poly([
    (-WIDTH / 2, -177.56),
    (WIDTH / 2, -126.76),
    (WIDTH / 2, 137.51),
    s3d.arc(center=(0, ARC_CENTER_Y), r=ARC_RADIUS, start=ARC_START, end=ARC_END),
]), THICKNESS)
s3d.hole(plate, HOLE_DIAMETER, on=(-0.0635, 132.22))