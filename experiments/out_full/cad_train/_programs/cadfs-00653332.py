import sand3d as s3d

DISK_RADIUS = 7.85
DISK_THICKNESS = 1.7
PEG_RADIUS = 1.25
PEG_HEIGHT = 2.5
OVERLAP = 0.01
SEGMENTS = 96

disk = s3d.cylinder("Disk", DISK_RADIUS * 2, DISK_THICKNESS)
peg = s3d.at(s3d.cylinder("Peg", PEG_RADIUS * 2, PEG_HEIGHT + OVERLAP), z=DISK_THICKNESS - OVERLAP)
s3d.join(disk, peg)