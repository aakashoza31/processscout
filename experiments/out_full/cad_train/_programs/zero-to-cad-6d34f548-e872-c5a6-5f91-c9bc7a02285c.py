import sand3d as s3d
import math
OUTER_DIAMETER = 80.0
WALL_THICKNESS = 5.0
HOUSING_LENGTH = 70.0
POCKET_WIDTH = 30.0
POCKET_HEIGHT = 20.0
POCKET_DEPTH = 40.0
POCKET_OFFSET = 10.0
OPENING_FILLET_RADIUS = 2.0
housing = s3d.cylinder("CylindricalHousing", OUTER_DIAMETER, HOUSING_LENGTH)
s3d.hole(housing, OUTER_DIAMETER - 2 * WALL_THICKNESS, depth=HOUSING_LENGTH - WALL_THICKNESS, on=housing.face("top"))
pocket_tool = s3d.box("PocketCutter", POCKET_WIDTH, POCKET_HEIGHT, POCKET_DEPTH + WALL_THICKNESS)
pocket_tool = s3d.at(pocket_tool, x=POCKET_OFFSET, z=-(WALL_THICKNESS / 2))
s3d.cut(housing, pocket_tool)
s3d.chamfer(housing, OPENING_FILLET_RADIUS, angle=30)
