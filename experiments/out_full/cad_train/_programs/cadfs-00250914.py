import sand3d as s3d

DISK_RADIUS = 31.15
DISK_DEPTH = 6.0
BOSS_RADIUS = 4.17
BOSS_LENGTH = 8.0
SHELL_THICKNESS = 2.45

disk = s3d.at(s3d.cylinder("Disk", DISK_RADIUS * 2, DISK_DEPTH), z=BOSS_LENGTH)
boss = s3d.cylinder("Boss", BOSS_RADIUS * 2, BOSS_LENGTH)
s3d.join(disk, boss)
cavity_radius = BOSS_RADIUS - SHELL_THICKNESS
cavity_depth = BOSS_LENGTH - SHELL_THICKNESS
cavity = s3d.cylinder("Cavity", cavity_radius * 2, cavity_depth)
s3d.cut(disk, cavity)
