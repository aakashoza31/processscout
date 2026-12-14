import sand3d as s3d
import math

LEG_LENGTH = 80.0
LEG_WIDTH = 30.0
THICKNESS = 10.0
RELIEF_RADIUS = 8.0
HOLE_DIAMETER = 5.0
HOLE_SPACING = 30.0
HOLE_OFFSET = 15.0
CHAMFER_ANGLE = 30.0
CHAMFER_DISTANCE = THICKNESS * math.tan(math.radians(CHAMFER_ANGLE))

bracket = s3d.tube("Bracket", 2 * (THICKNESS + LEG_WIDTH), 2 * THICKNESS, LEG_LENGTH)
s3d.chamfer(bracket, CHAMFER_DISTANCE, edges="all")
relief = s3d.at(s3d.cylinder("relief tool", 2 * RELIEF_RADIUS, THICKNESS / 2), x=THICKNESS + RELIEF_RADIUS, y=-THICKNESS / 4, z=LEG_LENGTH - THICKNESS / 2, rx=90)
s3d.cut(bracket, relief)
s3d.hole(bracket, HOLE_DIAMETER, depth=THICKNESS + LEG_WIDTH + 2, on=s3d.grid(4, 1, HOLE_SPACING).turn(ry=90).move(y=THICKNESS / 2, z=THICKNESS + HOLE_OFFSET))