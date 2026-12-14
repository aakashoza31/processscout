import sand3d as s3d
DISK_RADIUS = 15
DISK_THICKNESS = 2
BOSS_RADIUS = 4
TOP_BOSS_LENGTH = 2.25
BOTTOM_BOSS_LENGTH = 5
BORE_RADIUS = 2.2
z_bottom = -BOTTOM_BOSS_LENGTH
z_disk_top = DISK_THICKNESS
z_top = z_disk_top + TOP_BOSS_LENGTH
part = s3d.revolve("Stepped disk", [(BORE_RADIUS, z_bottom), (BOSS_RADIUS, z_bottom), (BOSS_RADIUS, 0), (DISK_RADIUS, 0), (DISK_RADIUS, z_disk_top), (BOSS_RADIUS, z_disk_top), (BOSS_RADIUS, z_top), (BORE_RADIUS, z_top)])
s3d.transform(part, z=BOTTOM_BOSS_LENGTH)