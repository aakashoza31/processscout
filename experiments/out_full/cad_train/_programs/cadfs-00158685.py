import sand3d as s3d

WIDTH = 254
HEIGHT = 177.8
DEPTH = 5.08
SCALLOP_DIAMETER = 25.4
SCALLOP_RADIUS = SCALLOP_DIAMETER / 2
SCALLOP_COUNT = 7

outline = s3d.poly([
    (-WIDTH / 2, -HEIGHT / 2),
    s3d.arc(center=(-WIDTH / 2, -HEIGHT / 2 + SCALLOP_RADIUS), r=SCALLOP_RADIUS, start=-90, end=-270),
    s3d.arc(center=(-WIDTH / 2, -HEIGHT / 2 + SCALLOP_RADIUS * 3), r=SCALLOP_RADIUS, start=-90, end=-270),
    s3d.arc(center=(-WIDTH / 2, -HEIGHT / 2 + SCALLOP_RADIUS * 5), r=SCALLOP_RADIUS, start=-90, end=-270),
    s3d.arc(center=(-WIDTH / 2, -HEIGHT / 2 + SCALLOP_RADIUS * 7), r=SCALLOP_RADIUS, start=-90, end=-270),
    s3d.arc(center=(-WIDTH / 2, -HEIGHT / 2 + SCALLOP_RADIUS * 9), r=SCALLOP_RADIUS, start=-90, end=-270),
    s3d.arc(center=(-WIDTH / 2, -HEIGHT / 2 + SCALLOP_RADIUS * 11), r=SCALLOP_RADIUS, start=-90, end=-270),
    s3d.arc(center=(-WIDTH / 2, -HEIGHT / 2 + SCALLOP_RADIUS * 13), r=SCALLOP_RADIUS, start=-90, end=-270),
    (WIDTH / 2, HEIGHT / 2),
    (WIDTH / 2, -HEIGHT / 2),
])
plate = s3d.extrude("ScallopedPlate", outline, DEPTH)