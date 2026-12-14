import sand3d as s3d
import math

DEPTH = 4.0
BEVEL_WIDTH = 1.85

# Sketch outline coordinates in millimetres, rounded to the nearest 0.01.
outline = [(-72.10, 12.52), (48.03, 0.00), (51.90, -13.11), (55.17, -13.11), (60.06, 0.00), (86.17, -13.11), (119.62, 0.00), (121.59, 18.90), (81.59, 26.89), (-78.32, 21.59)]
plate = s3d.extrude("ParametricPlate", s3d.poly(outline), DEPTH, both=True)
s3d.chamfer(plate, BEVEL_WIDTH, edges="side")
s3d.at(plate, x=-22.01, y=-6.87, z=2)
