import sand3d as s3d
import math

HALF_DEPTH = 15 / 2
BASE_Y = 4.5
SHOULDER_Y = 6.5
TOP_Y = 22.5
SHOULDER_X = 12.5
RIGHT_X = 17.5
LEFT_X = -22.5
LEFT_EDGE_X = -27.5
NECK_HALF_WIDTH = 7.5
NECK_BOTTOM_Y = 3.0

body = s3d.extrude("Body", s3d.poly([(5, BASE_Y - 12.75), (RIGHT_X + 5, BASE_Y - 12.75), (RIGHT_X + 5, SHOULDER_Y - 12.75), (SHOULDER_X + 5, SHOULDER_Y - 12.75), (SHOULDER_X + 5, TOP_Y - 12.75), (LEFT_X + 5, TOP_Y - 12.75), (LEFT_X + 5, SHOULDER_Y - 12.75), (LEFT_EDGE_X + 5, SHOULDER_Y - 12.75), (LEFT_EDGE_X + 5, BASE_Y - 12.75)]), 2 * HALF_DEPTH, both=True)
s3d.at(body, z=HALF_DEPTH)
boss = s3d.at(s3d.cylinder("Revolved boss", 2 * NECK_HALF_WIDTH, BASE_Y - NECK_BOTTOM_Y), rx=-90, x=5, y=NECK_BOTTOM_Y - 12.75, z=HALF_DEPTH)
s3d.join(body, boss)