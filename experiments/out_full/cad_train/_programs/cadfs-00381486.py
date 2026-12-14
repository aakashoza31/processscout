import sand3d as s3d
import math

BODY_RADIUS = 9.1
BODY_LENGTH = 6.0
SHOULDER_RADIUS = 11.0
SHOULDER_LENGTH = 2.0
STEM_RADIUS = 11.0
STEM_LENGTH = 5.5
DISK_RADIUS = 20.0
DISK_THICKNESS = 1.0
DISK_OFFSET = 6.9
BORE_RADIUS = 7.5
CHAMFER_WIDTH = 5.5
CHAMFER_ANGLE = 36.0
SEGMENTS = 128

body = s3d.at(s3d.cylinder("Part", BODY_RADIUS * 2, BODY_LENGTH), z=0)
shoulder = s3d.at(s3d.cylinder("Shoulder", SHOULDER_RADIUS * 2, SHOULDER_LENGTH), z=BODY_LENGTH)
stem = s3d.at(s3d.cylinder("Stem", STEM_RADIUS * 2, STEM_LENGTH), z=BODY_LENGTH + SHOULDER_LENGTH)
disk = s3d.at(s3d.cylinder("Disk", DISK_RADIUS * 2, DISK_THICKNESS), z=BODY_LENGTH + DISK_OFFSET)
part = s3d.join(body, shoulder, stem, disk)
s3d.hole(part, BORE_RADIUS * 2)
