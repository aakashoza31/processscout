import sand3d as s3d

ARM_WIDTH = 2 * 6.34
END_CENTER = 68.2625
END_RADIUS = 6.35
HOLE_RADIUS = 3.175
CENTER_HOLE_RADIUS = 6.35
THICKNESS = 6.35
ARM_LENGTH = 2 * END_CENTER

body = s3d.extrude("body", s3d.rect(ARM_LENGTH, ARM_WIDTH), THICKNESS)
vertical = s3d.extrude("vertical arm", s3d.rect(ARM_WIDTH, ARM_LENGTH), THICKNESS)
s3d.join(body, vertical)
ends = s3d.at(s3d.cylinder("rounded end", 2 * END_RADIUS, THICKNESS), on=s3d.ring(4, END_CENTER, start=0, angle=360))
s3d.join(body, ends)
hub = s3d.cylinder("central hub", ARM_WIDTH, THICKNESS)
s3d.join(body, hub)
s3d.hole(body, 2 * HOLE_RADIUS, on=s3d.ring(4, END_CENTER, start=0, angle=360))
s3d.hole(body, 2 * CENTER_HOLE_RADIUS, on=(0, 0))