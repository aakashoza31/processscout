import sand3d as s3d
import math

OUTER_RADIUS = 40.0
SHELL_THICKNESS = 3.0
HEIGHT = 30.0
LIP_HEIGHT = 5.0
LIP_ANGLE = 20.0
LATCH_BOSS_RADIUS = 6.0
LATCH_BOSS_HEIGHT = 8.0
CHAMFER_SIZE = 0.2
MOUNT_HOLE_RADIUS = 2.0
BOSS_OVERLAP = 0.5

inner_radius = OUTER_RADIUS - SHELL_THICKNESS
lip_extension = LIP_HEIGHT * math.tan(math.radians(LIP_ANGLE))
lip_outer_radius = OUTER_RADIUS + lip_extension
lip_inner_radius = inner_radius + lip_extension
mount_radius = OUTER_RADIUS - SHELL_THICKNESS / 2
boss_center_x = inner_radius - LATCH_BOSS_RADIUS + BOSS_OVERLAP
boss_bottom = HEIGHT - LATCH_BOSS_HEIGHT - 2

shell = s3d.tube("shell", OUTER_RADIUS * 2, inner_radius * 2, HEIGHT)
lip_profile = s3d.circle(lip_outer_radius * 2)
lip = s3d.extrude("lip", lip_profile, LIP_HEIGHT)
lip = s3d.hole(lip, lip_inner_radius * 2)
lip = s3d.at(lip, z=HEIGHT)
shell = s3d.join(shell, lip)
s3d.hole(shell, MOUNT_HOLE_RADIUS * 2, depth=HEIGHT + LIP_HEIGHT + 2 * (SHELL_THICKNESS + MOUNT_HOLE_RADIUS), on=s3d.ring(4, mount_radius))
boss = s3d.at(s3d.cylinder("latch boss", LATCH_BOSS_RADIUS * 2, LATCH_BOSS_HEIGHT), x=boss_center_x, z=boss_bottom)
s3d.join(shell, boss)