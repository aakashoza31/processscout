import sand3d as s3d
import math

OUTER_DIAMETER = 100.0
SHELL_THICKNESS = 5.0
RIB_RADIAL_THICKNESS = 8.0
RIB_HEIGHT = 6.0
BOSS_DIAMETER = 30.0
BOSS_HEIGHT = 12.0
VENT_SLOT_LENGTH = 20.0
VENT_SLOT_WIDTH = 4.0
VENT_COUNT = 6
CHAMFER_SIZE = 0.5
MOUNT_HOLE_DIAMETER = 6.0
MOUNT_HOLE_OFFSET = 15.0

base = s3d.cylinder("base", OUTER_DIAMETER, SHELL_THICKNESS)
rib = s3d.at(s3d.cylinder("rib", OUTER_DIAMETER - 2 * RIB_RADIAL_THICKNESS, RIB_HEIGHT), z=SHELL_THICKNESS)
s3d.join(base, rib)
boss = s3d.at(s3d.cylinder("boss", BOSS_DIAMETER, BOSS_HEIGHT), z=SHELL_THICKNESS + RIB_HEIGHT)
s3d.join(base, boss)
vent_depth = SHELL_THICKNESS / 2
vent_tool = s3d.at(s3d.extrude("vent cutter", s3d.rect(VENT_SLOT_WIDTH, VENT_SLOT_LENGTH), vent_depth + CHAMFER_SIZE / 10), z=SHELL_THICKNESS + RIB_HEIGHT + BOSS_HEIGHT - vent_depth)
# Six equally spaced vent centres on the boss, with every slot kept parallel to Y.
vent_radius = BOSS_DIAMETER / 2 * 0.8
vent_frames = [s3d.Frame((vent_radius, 0, 0)), s3d.Frame((vent_radius / 2, vent_radius * math.sqrt(3) / 2, 0)), s3d.Frame((-vent_radius / 2, vent_radius * math.sqrt(3) / 2, 0)), s3d.Frame((-vent_radius, 0, 0)), s3d.Frame((-vent_radius / 2, -vent_radius * math.sqrt(3) / 2, 0)), s3d.Frame((vent_radius / 2, -vent_radius * math.sqrt(3) / 2, 0))]
s3d.cut(base, s3d.at(vent_tool, on=vent_frames))
s3d.hole(base, MOUNT_HOLE_DIAMETER, on=s3d.ring(4, OUTER_DIAMETER / 2 - SHELL_THICKNESS / 2))
s3d.chamfer(base, CHAMFER_SIZE, angle=80)