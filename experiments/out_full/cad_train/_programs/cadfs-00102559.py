import sand3d as s3d

LENGTH = 2867
HEIGHT = 60
DEPTH = 40
EXTRUSION_OFFSET = 25
WALL = 3
OUTER_RADIUS = 5
INNER_RADIUS = 1

outer = s3d.extrude("ShelledFilletedTube", s3d.rect(HEIGHT, DEPTH, r=OUTER_RADIUS), LENGTH)
inner = s3d.extrude("inner", s3d.rect(HEIGHT - 2 * WALL, DEPTH - 2 * WALL, r=INNER_RADIUS), LENGTH)

outer = s3d.at(outer, x=-LENGTH / 2, y=0, z=EXTRUSION_OFFSET)
inner = s3d.at(inner, x=-LENGTH / 2, y=0, z=EXTRUSION_OFFSET + WALL)
outer = s3d.transform(outer, ry=90)
inner = s3d.transform(inner, ry=90)
s3d.cut(outer, inner)
