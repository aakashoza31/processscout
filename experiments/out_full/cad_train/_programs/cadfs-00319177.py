import sand3d as s3d

DISK_DIAMETER = 330.2
DISK_RADIUS = DISK_DIAMETER / 2
DISK_THICKNESS = 12.7
NOTCH_WIDTH = 25.4
NOTCH_DEPTH = 12.7
NOTCH_COUNT = 4

part = s3d.extrude("Part", s3d.circle(DISK_DIAMETER), DISK_THICKNESS)
notch = s3d.extrude("Notch", s3d.rect(NOTCH_WIDTH, NOTCH_DEPTH * 2), DISK_THICKNESS * 2)
notches = s3d.at(notch, on=s3d.ring(NOTCH_COUNT, DISK_RADIUS))
s3d.cut(part, notches)