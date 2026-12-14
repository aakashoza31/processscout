import sand3d as s3d
import math

PLATE_WIDTH = 100.0
PLATE_HEIGHT = 130.0
PLATE_DEPTH = 5.0
HOLE_WIDTH = 20.0
HOLE_HEIGHT = 30.0
HOLE_LEFT = 20.0
HOLE_BOTTOM = 25.0
CHAMFER_WIDTH = 5.0
CHAMFER_ANGLE = 35.53
CHAMFER_DROP = CHAMFER_WIDTH * math.tan(math.radians(CHAMFER_ANGLE))

plate = s3d.box("ParametricPlate", PLATE_WIDTH, PLATE_HEIGHT, PLATE_DEPTH)
opening = s3d.extrude("opening tool", s3d.rect(HOLE_WIDTH, HOLE_HEIGHT), PLATE_DEPTH + 2)
opening = s3d.at(opening, x=-PLATE_WIDTH / 2 + HOLE_LEFT + HOLE_WIDTH / 2, y=HOLE_BOTTOM + HOLE_HEIGHT / 2 - PLATE_HEIGHT / 2, z=-1)
plate = s3d.cut(plate, opening)
bevel_profile = s3d.poly([(0, PLATE_DEPTH - CHAMFER_DROP), (0, PLATE_DEPTH), (CHAMFER_WIDTH, PLATE_DEPTH)])
bevel_tool = s3d.extrude("bevel tool", bevel_profile, PLATE_WIDTH + 2)
bevel_tool = s3d.at(bevel_tool, x=-PLATE_WIDTH / 2 - 1, y=-PLATE_HEIGHT / 2, z=0, rx=90, rz=90)
plate = s3d.cut(plate, bevel_tool)