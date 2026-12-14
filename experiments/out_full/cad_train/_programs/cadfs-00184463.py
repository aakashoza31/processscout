import sand3d as s3d

DISK_RADIUS = 12.5
DISK_THICKNESS = 1.0
ENGRAVING_DEPTH = 0.3
MARK_HEIGHT = 6.0

disk = s3d.cylinder("Revolved disk", 2 * DISK_RADIUS, DISK_THICKNESS)
s3d.pocket(disk, s3d.text("1", MARK_HEIGHT), depth=ENGRAVING_DEPTH, on=disk.face("top"))