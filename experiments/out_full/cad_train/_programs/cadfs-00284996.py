import sand3d as s3d
LENGTH = 88.9
WIDTH = 25.4
DEPTH = 6.35
FILLET_RADIUS = 5.08

part = s3d.extrude("FilletedSolid", s3d.poly([(-WIDTH / 2, 0), (WIDTH / 2, 0), (WIDTH / 2, DEPTH - FILLET_RADIUS), s3d.arc(center=(WIDTH / 2 - FILLET_RADIUS, DEPTH - FILLET_RADIUS), r=FILLET_RADIUS, start=0, end=90), (-WIDTH / 2, DEPTH)]), LENGTH, on=s3d.Frame((-LENGTH / 2, 0, 0), normal=(1, 0, 0), up=(0, 0, 1)))