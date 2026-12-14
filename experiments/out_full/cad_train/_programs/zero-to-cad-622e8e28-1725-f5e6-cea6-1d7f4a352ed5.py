import sand3d as s3d
import math
OVERALL_LENGTH = 80.0
HOUSING_WIDTH = 40.0
HOUSING_THICKNESS = 30.0
WALL_THICKNESS = 3.0
BOSS_DIAMETER = 15.0
BOSS_HEIGHT = 12.0
ENTRY_LENGTH = 20.0
ENTRY_LARGE_DIAMETER = 25.0
ENTRY_SMALL_DIAMETER = 8.0
HOLE_DIAMETER = 6.0
COUNTERSINK_ANGLE = 82.0
CHAMFER_SIZE = 1.0
ENTRY_LARGE_RADIUS = ENTRY_LARGE_DIAMETER / 2
ENTRY_SMALL_RADIUS = ENTRY_SMALL_DIAMETER / 2
COUNTERSINK_DEPTH = (HOLE_DIAMETER / 2) / math.tan(math.radians(COUNTERSINK_ANGLE / 2))
profile = s3d.poly([(-HOUSING_WIDTH / 2, -HOUSING_THICKNESS / 2), (HOUSING_WIDTH / 2, -HOUSING_THICKNESS / 2), (HOUSING_WIDTH / 2, HOUSING_THICKNESS / 2 - ENTRY_LENGTH * 0.5), (HOUSING_WIDTH / 2 - ENTRY_LENGTH * 0.5, HOUSING_THICKNESS / 2), (-HOUSING_WIDTH / 2, HOUSING_THICKNESS / 2)])
housing = s3d.extrude('Housing', profile, OVERALL_LENGTH, on=s3d.Frame((0, 0, 0), normal=(1, 0, 0), up=(0, 0, 1)))
inner_profile = s3d.offset(profile, -WALL_THICKNESS)
cavity = s3d.extrude('HousingCavity', inner_profile, OVERALL_LENGTH - 2 * WALL_THICKNESS, on=s3d.Frame((WALL_THICKNESS, 0, 0), normal=(1, 0, 0), up=(0, 0, 1)))
s3d.cut(housing, cavity)
boss_y = (-HOUSING_WIDTH / 2 + (HOUSING_WIDTH / 2 - ENTRY_LENGTH * 0.5)) / 2
boss = s3d.at(s3d.cylinder('Boss', BOSS_DIAMETER, BOSS_HEIGHT), x=OVERALL_LENGTH / 2, y=boss_y, z=HOUSING_THICKNESS / 2)
s3d.join(housing, boss)
entry = s3d.cone('EntryCutter', ENTRY_LARGE_DIAMETER, ENTRY_LENGTH, d2=ENTRY_SMALL_DIAMETER)
entry = s3d.at(entry, x=-ENTRY_LENGTH/2, z=0, ry=90)
s3d.cut(housing, entry)
axial = s3d.cylinder('ThroughHoleTool', HOLE_DIAMETER, OVERALL_LENGTH)
axial = s3d.at(axial, x=0, ry=90)
s3d.cut(housing, axial)
s3d.chamfer(housing, CHAMFER_SIZE, edges='all')