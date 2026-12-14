import sand3d as s3d

LENGTH = 82
WIDTH = 30
THICKNESS = 10
END_RADIUS = WIDTH / 2
END_CENTER_X = LENGTH / 2 - END_RADIUS
LEFT_X = -LENGTH / 2
BEVEL = 0.7

outline = s3d.poly([
    (LEFT_X + 1, -WIDTH / 2),
    (END_CENTER_X, -WIDTH / 2),
    s3d.arc(center=(END_CENTER_X, 0), r=END_RADIUS, start=-90, end=90),
    (LEFT_X + 1, WIDTH / 2),
    (LEFT_X, WIDTH / 2 - 1),
    (LEFT_X, -WIDTH / 2 + 1),
])
plate = s3d.extrude("plate", outline, THICKNESS)
s3d.chamfer(plate, BEVEL, edges="top bottom")