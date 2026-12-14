import sand3d as s3d
import math

OUTER_RADIUS = 30.0
RING_WIDTH = 10.0
SHELL_THICKNESS = 2.0
SPLIT_ANGLE = 30.0
SEAL_LIP_HEIGHT = 1.0
SEAL_LIP_WIDTH_ANGLE = 10.0

LIP_RADIUS = OUTER_RADIUS - SHELL_THICKNESS
LIP_WIDTH = 2 * LIP_RADIUS * math.sin(math.radians(SEAL_LIP_WIDTH_ANGLE) / 2)
GAP_WIDTH = 2 * OUTER_RADIUS * math.sin(math.radians(SPLIT_ANGLE / 2))
CAVITY_HEIGHT = RING_WIDTH - 2 * SHELL_THICKNESS
CUTTER_WIDTH = RING_WIDTH * 1.2

shell = s3d.cylinder("shell", 2 * OUTER_RADIUS, RING_WIDTH)
cavity = s3d.at(s3d.cylinder("cavity", 2 * LIP_RADIUS, CAVITY_HEIGHT), z=SHELL_THICKNESS)
s3d.cut(shell, cavity)
lip = s3d.box("seal lip", LIP_WIDTH, SEAL_LIP_HEIGHT, RING_WIDTH)
lip = s3d.at(lip, x=LIP_RADIUS, z=0, rz=-SEAL_LIP_WIDTH_ANGLE / 2)
s3d.join(shell, lip)
gap = s3d.box("gap cutter", GAP_WIDTH, CUTTER_WIDTH, 2 * OUTER_RADIUS)
gap = s3d.at(gap, x=OUTER_RADIUS * math.cos(math.radians(SPLIT_ANGLE / 2)), y=OUTER_RADIUS * math.sin(math.radians(SPLIT_ANGLE / 2)), rz=SPLIT_ANGLE / 2)
s3d.cut(shell, gap)