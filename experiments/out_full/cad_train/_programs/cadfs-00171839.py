import sand3d as s3d

DISK_RADIUS = 45.0
DISK_DEPTH = 10.0
RIM_FILLET_RADIUS = 5.0
LETTER_HEIGHT = 11.0
LETTER_RAISE = 3.0
TEXT_CONTENT = "OREO"

disk = s3d.at(s3d.cylinder("Disk", DISK_RADIUS * 2, DISK_DEPTH), z=0)
s3d.fillet(disk, RIM_FILLET_RADIUS, edges="top")
lettering = s3d.extrude("Raised lettering", s3d.text(TEXT_CONTENT, LETTER_HEIGHT), LETTER_RAISE)
lettering = s3d.at(lettering, z=DISK_DEPTH)
s3d.join(disk, lettering)