import sand3d as s3d
import math

TEETH = 12
GEAR_DEPTH = 5.0
ROOT_RADIUS = 10.3
PITCH_RADIUS = 12.36
TIP_RADIUS = 14.425
BORE_RADIUS = 2.5
BOSS_RADIUS = 5.0
GROOVE_OUTER_RADIUS = 7.8
GROOVE_DEPTH = 1.5

root = s3d.cylinder("Gear root", 2 * ROOT_RADIUS, GEAR_DEPTH)
tooth_profile = s3d.poly([(ROOT_RADIUS * math.cos(math.radians(a)), ROOT_RADIUS * math.sin(math.radians(a))) for a in [-15, -12.7, -10.4, -8.1]] + [(TIP_RADIUS * math.cos(math.radians(-8.1)), TIP_RADIUS * math.sin(math.radians(-8.1))), (TIP_RADIUS * math.cos(math.radians(8.1)), TIP_RADIUS * math.sin(math.radians(8.1)))] + [(ROOT_RADIUS * math.cos(math.radians(a)), ROOT_RADIUS * math.sin(math.radians(a))) for a in [8.1, 10.4, 12.7, 15]])
tooth = s3d.extrude("Tooth", tooth_profile, GEAR_DEPTH)
teeth = s3d.at(tooth, on=s3d.ring(TEETH, 0))
s3d.join(root, teeth)
s3d.hole(root, 2 * BORE_RADIUS)
groove = s3d.tube("Groove cutter", 2 * GROOVE_OUTER_RADIUS, 2 * BOSS_RADIUS, GROOVE_DEPTH)
s3d.at(groove, z=GEAR_DEPTH - GROOVE_DEPTH)
s3d.cut(root, groove)