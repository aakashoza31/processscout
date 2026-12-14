import sand3d as s3d

PLATE_DEPTH = 29.0
EXTRUDE_OFFSET = 25.4
MAIN_HOLE_RADIUS = 36.0
MOUNT_HOLE_RADIUS = 3.4
END_RADIUS = 15.0
TOP_Y = 60.0
BOTTOM_Y = -60.0

profile = s3d.poly([
    (0, 75),
    s3d.arc(center=(0, 60), r=END_RADIUS, start=90, end=0),
    (40.7924, 30.6),
    s3d.arc(center=(0, 0), r=51.0, start=36.87, end=-36.87),
    (15, -60),
    s3d.arc(center=(0, -60), r=END_RADIUS, start=0, end=-90),
    (0, -75),
    s3d.arc(center=(0, -60), r=END_RADIUS, start=-90, end=-180),
    (-15, -60),
    (-40.7924, -30.6),
    s3d.arc(center=(0, 0), r=51.0, start=-143.13, end=-216.87),
    (-15, 60),
    s3d.arc(center=(0, 60), r=END_RADIUS, start=180, end=90),
])
plate = s3d.extrude("Plate", profile, PLATE_DEPTH, both=True)
s3d.hole(plate, MAIN_HOLE_RADIUS * 2)
s3d.hole(plate, MOUNT_HOLE_RADIUS * 2, on=[(0, TOP_Y), (0, BOTTOM_Y)])
s3d.at(plate, z=PLATE_DEPTH / 2)