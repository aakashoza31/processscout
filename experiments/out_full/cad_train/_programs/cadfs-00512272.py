import sand3d as s3d

LENGTH = 203.2
HEIGHT = 76.2
DEPTH = 12.7
FILLET_RADIUS = 12.7

solid = s3d.extrude("FilletedSolid", s3d.poly([
    (-HEIGHT / 2, 0),
    (HEIGHT / 2 - FILLET_RADIUS, 0),
    s3d.arc(center=(HEIGHT / 2 - FILLET_RADIUS, FILLET_RADIUS), r=FILLET_RADIUS, start=-90, end=0),
    (-HEIGHT / 2, DEPTH),
]), LENGTH, on=s3d.Frame((-LENGTH / 2, 0, 0), normal=(1, 0, 0), up=(0, 0, 1)))