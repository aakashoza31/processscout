import sand3d as s3d
import math
PLATE_RADIUS = 37.5
PLATE_THICKNESS = 3.0
MOUNTING_RADIUS = 33.5
MOUNTING_HOLE_RADIUS = 1.0
CENTER_BORE_RADIUS = 3.0
BOSS_RADIUS = 8.0
BOSS_TOP_RADIUS = BOSS_RADIUS - 2.0
BOSS_HEIGHT = 5.0
HOUSING_X_MIN = -32.2
HOUSING_X_MAX = -6.0
HOUSING_Y_HALF = 11.25
HOUSING_HEIGHT = 9.0
CAVITY_X_MIN = -30.4
CAVITY_X_MAX = -7.8
CAVITY_Y_HALF = 9.45
CAVITY_DEPTH = 4.0
SLOT_X_MIN = -21.1
SLOT_X_MAX = -17.1
SLOT_Y_HALF = HOUSING_Y_HALF
SCOOP_CENTER_X = -19.1
SCOOP_CENTER_Y = 19.0
SCOOP_RADIUS = 10.0
BEVEL_RADIUS = 0.35
BEVEL_SEGMENTS = 3
CUT_DEPTH = 25.0
plate = s3d.cylinder("Plate", 2 * PLATE_RADIUS, PLATE_THICKNESS)
boss = s3d.at(s3d.cone("CentralBoss", 2 * BOSS_RADIUS, BOSS_HEIGHT, d2=2 * BOSS_TOP_RADIUS), z=PLATE_THICKNESS)
s3d.join(plate, boss)
s3d.hole(plate, 2 * MOUNTING_HOLE_RADIUS, on=s3d.ring(4, MOUNTING_RADIUS))
s3d.hole(plate, 2 * CENTER_BORE_RADIUS)
housing_length = HOUSING_X_MAX - HOUSING_X_MIN
housing = s3d.at(s3d.box("Housing", housing_length, 2 * HOUSING_Y_HALF, HOUSING_HEIGHT), x=(HOUSING_X_MIN + HOUSING_X_MAX) / 2, z=PLATE_THICKNESS)
s3d.join(plate, housing)
cavity_length = CAVITY_X_MAX - CAVITY_X_MIN
cavity = s3d.at(s3d.box("HousingCavity", cavity_length, 2 * CAVITY_Y_HALF, CAVITY_DEPTH), x=(CAVITY_X_MIN + CAVITY_X_MAX) / 2, z=PLATE_THICKNESS + HOUSING_HEIGHT - CAVITY_DEPTH)
s3d.cut(plate, cavity)
slot_width = SLOT_X_MAX - SLOT_X_MIN
slot = s3d.at(s3d.box("HousingSlot", slot_width, 2 * SLOT_Y_HALF, CUT_DEPTH), x=(SLOT_X_MIN + SLOT_X_MAX) / 2, z=PLATE_THICKNESS + HOUSING_HEIGHT / 2 - CUT_DEPTH / 2)
s3d.cut(plate, slot)
scoop = s3d.at(s3d.cylinder("RearScoop", 2 * SCOOP_RADIUS, CUT_DEPTH), x=SCOOP_CENTER_X, y=SCOOP_CENTER_Y, z=PLATE_THICKNESS + HOUSING_HEIGHT / 2 - CUT_DEPTH / 2)
s3d.cut(plate, scoop)
s3d.chamfer(plate, BEVEL_RADIUS, angle=35)