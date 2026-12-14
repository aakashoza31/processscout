import sand3d as s3d
WIDTH = 127
HEIGHT = 189
CORNER_RADIUS = 20
THICKNESS = 6
OFFSET = 25
plate = s3d.extrude("Plate", s3d.poly([(-WIDTH / 2, -HEIGHT / 2), (WIDTH / 2, -HEIGHT / 2), (WIDTH / 2, HEIGHT / 2 - CORNER_RADIUS), s3d.arc(center=(WIDTH / 2 - CORNER_RADIUS, HEIGHT / 2 - CORNER_RADIUS), r=CORNER_RADIUS, start=0, end=90), (-WIDTH / 2 + CORNER_RADIUS, HEIGHT / 2), s3d.arc(center=(-WIDTH / 2 + CORNER_RADIUS, HEIGHT / 2 - CORNER_RADIUS), r=CORNER_RADIUS, start=90, end=180)]), THICKNESS)
s3d.at(plate, z=OFFSET)