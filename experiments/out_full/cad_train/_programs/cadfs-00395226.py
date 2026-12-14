import sand3d as s3d

THICKNESS = 10.0
HOLE_RADIUS = 14.0
HOLE_PITCH = 35.0
HOLE_COUNT = 5

profile = s3d.poly([
    (-114.0, 19.0), (114.0, 19.0), (114.0, 16.0), (99.0, 16.0),
    s3d.arc(center=(99.0, 6.0), r=10.0, start=90, end=180),
    (89.0, 1.0),
    s3d.arc(center=(69.0, 1.0), r=20.0, start=0, end=-90),
    (-69.0, -19.0),
    s3d.arc(center=(-69.0, 1.0), r=20.0, start=-90, end=-180),
    (-89.0, 1.0),
    s3d.arc(center=(-99.0, 6.0), r=10.0, start=0, end=90),
    (-114.0, 16.0),
])
plate = s3d.extrude("Plate", profile, THICKNESS, both=True)
s3d.hole(plate, 2 * HOLE_RADIUS, on=s3d.grid(HOLE_COUNT, 1, HOLE_PITCH))
s3d.at(plate, z=THICKNESS / 2)