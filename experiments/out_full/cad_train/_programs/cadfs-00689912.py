import sand3d as s3d

DISK_RADIUS = 100
DISK_THICKNESS = 12.5 + 12.5
PIN_RADIUS = 9.5
PIN_HEIGHT = 25

disk = s3d.extrude("disk", s3d.circle(2 * DISK_RADIUS), DISK_THICKNESS, both=True, on=s3d.Frame(normal=(0, 1, 0)))
pin = s3d.at(s3d.cylinder("pin", 2 * PIN_RADIUS, PIN_HEIGHT), z=DISK_RADIUS)
s3d.join(disk, pin)