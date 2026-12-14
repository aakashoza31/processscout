import sand3d as s3d

WIDTH = 26
LENGTH = 43
DEPTH = 25
FILLET_RADIUS = 5

profile = s3d.poly([(-WIDTH / 2, LENGTH / 2), (-WIDTH / 2, -LENGTH / 2 + FILLET_RADIUS), s3d.arc(center=(-WIDTH / 2 + FILLET_RADIUS, -LENGTH / 2 + FILLET_RADIUS), r=FILLET_RADIUS, start=180, end=270), (WIDTH / 2 - FILLET_RADIUS, -LENGTH / 2), s3d.arc(center=(WIDTH / 2 - FILLET_RADIUS, -LENGTH / 2 + FILLET_RADIUS), r=FILLET_RADIUS, start=270, end=360), (WIDTH / 2, LENGTH / 2)])
part = s3d.extrude("Part", profile, DEPTH)