import sand3d as s3d

WIDTH = 39.46
HEIGHT = 75.96
DEPTH = 25.4
DRAFT_ANGLE = 3

profile = s3d.poly([(-WIDTH / 2, -29.36), (-WIDTH / 2, HEIGHT / 2), (WIDTH / 2, HEIGHT / 2), (WIDTH / 2, -HEIGHT / 2)])
part = s3d.extrude("DraftedExtrusion", profile, DEPTH, taper=DRAFT_ANGLE)
