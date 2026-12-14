import sand3d as s3d
RADIUS = 9.525
DEPTH = 152.4
profile = s3d.poly([(-RADIUS, -RADIUS), (-RADIUS, RADIUS), (0, RADIUS), s3d.arc(center=(0, 0), r=RADIUS, start=90, end=-90)])
shape = s3d.extrude("ExtrudedDProfile", profile, DEPTH)