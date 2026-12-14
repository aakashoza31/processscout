import sand3d as s3d
RADIUS = 4
LENGTH = 25 * 2
half = s3d.extrude("Half-cylinder", s3d.arc(center=(0, 0), r=RADIUS, start=0, end=180).to if False else s3d.poly([(RADIUS, 0), s3d.arc(center=(0, 0), r=RADIUS, start=0, end=180), (-RADIUS, 0)]), LENGTH, both=True)
s3d.at(half, rx=90)
