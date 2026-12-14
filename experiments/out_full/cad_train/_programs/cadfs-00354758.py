import sand3d as s3d

OUTER_RADIUS = 25.4
INNER_RADIUS = 22.225
LENGTH = 1232.9414

profile = s3d.poly([
    s3d.arc(center=(0, 12.7), r=OUTER_RADIUS, start=-90, end=-180),
    (-OUTER_RADIUS, 12.7),
    s3d.arc(center=(0, 12.7), r=INNER_RADIUS, start=180, end=270),
])
part = s3d.extrude("Quarter_annular_solid", profile, LENGTH)
s3d.transform(part, x=-LENGTH / 2, y=0, z=OUTER_RADIUS, ry=90)