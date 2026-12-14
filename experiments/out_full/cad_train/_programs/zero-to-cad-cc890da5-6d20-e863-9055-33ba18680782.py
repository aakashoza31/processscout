import sand3d as s3d
import math

HOUSING_LENGTH = 80.0
HOUSING_HEIGHT = 60.0
HOUSING_WIDTH = 50.0
WALL_THICKNESS = 3.0
TOP_WIDTH = 30.0
TOP_HEIGHT = 30.0
SLOT_WIDTH = 12.0
SLOT_HEIGHT = 20.0
SLOT_OFFSET = 15.0
BOSS_DIAMETER = 15.0
BOSS_HEIGHT = 20.0
CHAMFER_SIZE = 1.0
HOLE_DIAMETER = 5.0
HOLE_SPACING = 20.0

side_slope = (HOUSING_WIDTH - TOP_WIDTH) / (2 * HOUSING_LENGTH)
side_angle = math.degrees(math.atan(side_slope))
housing = s3d.loft("housing",
    s3d.at(s3d.rect(HOUSING_WIDTH, HOUSING_HEIGHT), z=0),
    s3d.at(s3d.rect(TOP_WIDTH, TOP_HEIGHT), z=HOUSING_LENGTH))
inner_width0 = HOUSING_WIDTH - 2 * WALL_THICKNESS - (HOUSING_WIDTH - TOP_WIDTH) * WALL_THICKNESS / HOUSING_LENGTH
inner_height0 = HOUSING_HEIGHT - 2 * WALL_THICKNESS - (HOUSING_HEIGHT - TOP_HEIGHT) * WALL_THICKNESS / HOUSING_LENGTH
inner_width1 = HOUSING_WIDTH - 2 * WALL_THICKNESS - (HOUSING_WIDTH - TOP_WIDTH) * (HOUSING_LENGTH - WALL_THICKNESS) / HOUSING_LENGTH
inner_height1 = HOUSING_HEIGHT - 2 * WALL_THICKNESS - (HOUSING_HEIGHT - TOP_HEIGHT) * (HOUSING_LENGTH - WALL_THICKNESS) / HOUSING_LENGTH
cavity = s3d.loft("cavity",
    s3d.at(s3d.rect(inner_width0, inner_height0), z=WALL_THICKNESS),
    s3d.at(s3d.rect(inner_width1, inner_height1), z=HOUSING_LENGTH - WALL_THICKNESS))
s3d.cut(housing, cavity)
slot_z = HOUSING_LENGTH / 2
slot_x = HOUSING_WIDTH / 2 - side_slope * slot_z
slot = s3d.box("slot cutter", WALL_THICKNESS * 2, SLOT_WIDTH, SLOT_HEIGHT)
slot = s3d.at(slot, x=slot_x, y=SLOT_OFFSET, z=slot_z, ry=-side_angle)
s3d.cut(housing, slot)
boss_z = HOUSING_LENGTH / 2
boss_x = -(HOUSING_WIDTH / 2 - side_slope * boss_z)
boss = s3d.cylinder("boss", BOSS_DIAMETER, BOSS_HEIGHT)
boss = s3d.at(boss, x=boss_x - BOSS_HEIGHT * math.cos(math.atan(side_slope)), z=boss_z - BOSS_HEIGHT / 2 * math.sin(math.atan(side_slope)), ry=90 - side_angle)
s3d.join(housing, boss)
s3d.hole(housing, HOLE_DIAMETER, on=s3d.grid(1, 2, 0, HOLE_SPACING).turn(ry=90).move(z=HOUSING_LENGTH / 2))
s3d.chamfer(housing, CHAMFER_SIZE, edges="top", angle=30)