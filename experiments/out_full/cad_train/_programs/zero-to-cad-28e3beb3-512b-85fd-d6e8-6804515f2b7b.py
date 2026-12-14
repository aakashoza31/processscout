import sand3d as s3d
import math
ARM_LENGTH = 40.0
ARM_WIDTH = 12.0
ARM_THICKNESS = 6.0
BASE_THICKNESS = 4.0
BOSS_DIAMETER = 15.0
BOSS_HEIGHT = 12.0
THREAD_DIAMETER = 10.0
TIP_RADIUS = 2.0
CHAMFER_SIZE = 0.8
RIB_HEIGHT = 3.0
RIB_THICKNESS = 2.0
TAPER_HEIGHT = 4.0
TAPER_RADIUS = 6.0
BAR_LENGTH = ARM_LENGTH * 2
BOSS_RADIUS = BOSS_DIAMETER / 2
THREAD_RADIUS = THREAD_DIAMETER / 2
HOLE_DEPTH = BOSS_HEIGHT + TAPER_HEIGHT + BASE_THICKNESS
base = s3d.box("cross", ARM_WIDTH, BAR_LENGTH, BASE_THICKNESS)
horizontal = s3d.box("crossarm", BAR_LENGTH, ARM_WIDTH, BASE_THICKNESS)
s3d.join(base, horizontal)
s3d.fillet(base, TIP_RADIUS, edges="side")
boss = s3d.cylinder("boss", BOSS_DIAMETER, BOSS_HEIGHT)
taper = s3d.cylinder("taper", TAPER_RADIUS * 2, TAPER_HEIGHT)
s3d.at(taper, z=BOSS_HEIGHT)
s3d.join(boss, taper)
s3d.hole(boss, THREAD_DIAMETER, depth=HOLE_DEPTH, on=(0, 0))
s3d.chamfer(boss, CHAMFER_SIZE, edges="bottom")
ribs = s3d.at(s3d.box("rib", RIB_THICKNESS, RIB_HEIGHT, BASE_THICKNESS), on=s3d.ring(4, ARM_LENGTH / 2, start=0, angle=270))
s3d.join(base, ribs)
s3d.join(base, boss)