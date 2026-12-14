import sand3d as s3d

OUTER_RADIUS = 12.7
HOLE_RADIUS = OUTER_RADIUS / 2
CENTER_OFFSET = 67.7291
THICKNESS = 1.5875
EXTRUDE_OFFSET = 25.4

profile = s3d.poly([
    s3d.arc(center=(0, CENTER_OFFSET), r=OUTER_RADIUS, start=0, end=180),
    s3d.arc(center=(0, -CENTER_OFFSET), r=OUTER_RADIUS, start=180, end=360),
])
plate = s3d.extrude("CapsulePlate", profile, THICKNESS)
s3d.hole(plate, HOLE_RADIUS * 2, on=[(0, CENTER_OFFSET), (0, -CENTER_OFFSET)])