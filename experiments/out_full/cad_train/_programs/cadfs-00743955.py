import sand3d as s3d

DISK_RADIUS = 75.0
DISK_THICKNESS = 25.0
BOSS_RADIUS = 9.5
BOSS_OFFSET = 65.0
BOSS_LENGTH = 25.0


disk = s3d.at(s3d.cylinder("MainDisk", DISK_RADIUS * 2, DISK_THICKNESS), z=-DISK_THICKNESS / 2)
boss = s3d.at(s3d.cylinder("RadialBoss", BOSS_RADIUS * 2, BOSS_LENGTH), x=BOSS_OFFSET, z=0, ry=90)
s3d.join(disk, boss)