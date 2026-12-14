import sand3d as s3d
import math
OUTER_RADIUS = 45.0
CAP_HEIGHT = 40.0
STEP1_RADIUS = 30.0
STEP2_RADIUS = 20.0
STEP1_HEIGHT = 10.0
STEP2_HEIGHT = 8.0
CAVITY_EXTRA = 2.0
FILLET_RADIUS = 1.5
CENTRAL_HOLE_RADIUS = 5.0
BOSS_RADIUS = 8.0
BOSS_HEIGHT = 6.0
SLOT_WIDTH = 4.0
SLOT_HEIGHT = 15.0
SLOT_COUNT = 6
SLOT_SPACING = 20.0
SLOT_DEPTH = OUTER_RADIUS - STEP2_RADIUS - 2.0
CAVITY_DEPTH = STEP1_HEIGHT + STEP2_HEIGHT + CAVITY_EXTRA
cap = s3d.cylinder("cap", OUTER_RADIUS * 2, CAP_HEIGHT)
lower = s3d.cylinder("lower cavity", STEP1_RADIUS * 2, STEP1_HEIGHT + CAVITY_EXTRA)
upper = s3d.at(s3d.cylinder("upper cavity", STEP2_RADIUS * 2, STEP2_HEIGHT + CAVITY_EXTRA), z=STEP1_HEIGHT)
s3d.cut(cap, lower, upper)
s3d.chamfer(cap, FILLET_RADIUS, edges="all", angle=20.0)
s3d.hole(cap, CENTRAL_HOLE_RADIUS * 2)
boss = s3d.at(s3d.cylinder("boss", BOSS_RADIUS * 2, BOSS_HEIGHT), z=CAP_HEIGHT)
s3d.join(cap, boss)
slots = s3d.at(s3d.box("vent", SLOT_WIDTH, SLOT_HEIGHT, SLOT_DEPTH), on=s3d.grid(SLOT_COUNT, 1, SLOT_SPACING), z=CAP_HEIGHT + BOSS_HEIGHT - SLOT_DEPTH)
s3d.cut(cap, slots)