import sand3d as s3d
import math

OVERALL_LENGTH = 70.0
ARM_WIDTH = 15.0
BOSS_DIAMETER = 30.0
BOSS_HEIGHT = 12.0
SHELL_THICKNESS = 3.0
CHAMFER_SIZE = 0.8
HOLE_DIAMETER = 8.0
CSK_DIAMETER = HOLE_DIAMETER * 1.5
CSK_ANGLE = 82.0
HOLE_OFFSET = OVERALL_LENGTH - 12.0
RIB_WIDTH = ARM_WIDTH * 0.6
RIB_HEIGHT = SHELL_THICKNESS * 2
RIB_LENGTH = OVERALL_LENGTH * 0.4
BAR_LENGTH = 2 * OVERALL_LENGTH + BOSS_DIAMETER

cross = s3d.extrude("Cross", s3d.rect(ARM_WIDTH, BAR_LENGTH), BOSS_HEIGHT)
other_bar = s3d.extrude("Other bar", s3d.rect(BAR_LENGTH, ARM_WIDTH), BOSS_HEIGHT)
s3d.join(cross, other_bar)
boss = s3d.cylinder("Boss", BOSS_DIAMETER, BOSS_HEIGHT)
s3d.join(cross, boss)
s3d.hole(cross, HOLE_DIAMETER, on=[(HOLE_OFFSET, 0), (-HOLE_OFFSET, 0), (0, HOLE_OFFSET), (0, -HOLE_OFFSET)], csk=(CSK_DIAMETER, CSK_ANGLE))
s3d.chamfer(cross, CHAMFER_SIZE, angle=30)

def rib(angle):
    piece = s3d.extrude("Rib", s3d.rect(RIB_WIDTH, RIB_LENGTH), RIB_HEIGHT)
    return s3d.at(piece, x=-OVERALL_LENGTH / 2 * math.sin(math.radians(angle)), y=OVERALL_LENGTH / 2 * math.cos(math.radians(angle)), z=(BOSS_HEIGHT - RIB_HEIGHT) / 2, rz=angle)

s3d.join(cross, rib(0), rib(90), rib(180), rib(270))