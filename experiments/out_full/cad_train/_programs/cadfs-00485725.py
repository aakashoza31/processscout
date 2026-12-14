import sand3d as s3d

LENGTH = 100.0
WIDTH = 15.0
LEFT_CORNER_RADIUS = 5.0
THICKNESS = 10.0
HOLE_X_POSITIONS = [-45.75, -26.75, 20.0, 40.0]

profile = s3d.poly([
    (LENGTH / 2, WIDTH / 2),
    (-LENGTH / 2 + LEFT_CORNER_RADIUS, WIDTH / 2),
    s3d.arc(center=(-LENGTH / 2 + LEFT_CORNER_RADIUS, WIDTH / 2 - LEFT_CORNER_RADIUS), r=LEFT_CORNER_RADIUS, start=90, end=180),
    (-LENGTH / 2, -WIDTH / 2 + LEFT_CORNER_RADIUS),
    s3d.arc(center=(-LENGTH / 2 + LEFT_CORNER_RADIUS, -WIDTH / 2 + LEFT_CORNER_RADIUS), r=LEFT_CORNER_RADIUS, start=180, end=270),
    (LENGTH / 2, -WIDTH / 2),
])
bar = s3d.extrude("Bar", profile, THICKNESS)
s3d.hole(bar, 3.0, on=[(HOLE_X_POSITIONS[0], 0), (HOLE_X_POSITIONS[1], 0)])
s3d.hole(bar, 3.5, on=[(HOLE_X_POSITIONS[2], 0), (HOLE_X_POSITIONS[3], 0)])