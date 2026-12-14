import sand3d as s3d

DISK_RADIUS = 12.0
DISK_THICKNESS = 2.0
TEXT_HEIGHT = 10.0
CUTTER_DEPTH = 4.0
RADIAL_SEGMENTS = 96

disk = s3d.cylinder("Disk", DISK_RADIUS * 2, DISK_THICKNESS)
cutter = s3d.extrude("T_Cutter", s3d.text("T", TEXT_HEIGHT), CUTTER_DEPTH)
cutter = s3d.at(cutter, z=-1.0)
s3d.cut(disk, cutter)