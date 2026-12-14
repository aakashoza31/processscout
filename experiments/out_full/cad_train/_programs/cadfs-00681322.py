import sand3d as s3d

WIDTH = 40.0
LOWER_DEPTH = 20.0
ARC_RADIUS = WIDTH / 2.0
EXTRUSION_DEPTH = 100.0
EXTRUSION_OFFSET = 25.0
GROOVE_COUNT = 9
GROOVE_PITCH = 10.0
GROOVE_WIDTH = 1.0
GROOVE_DEPTH = 1.0
GROOVE_START = EXTRUSION_OFFSET + 9.0

profile = s3d.poly([(-WIDTH / 2, -LOWER_DEPTH), (WIDTH / 2, -LOWER_DEPTH), (WIDTH / 2, 0), s3d.arc(center=(0, 0), r=ARC_RADIUS, start=0, end=180)])
part = s3d.extrude("Part", profile, EXTRUSION_DEPTH)
cutter = s3d.box("Groove cutter", WIDTH + 4, GROOVE_DEPTH, GROOVE_WIDTH)
frames = s3d.grid(1, GROOVE_COUNT, 0, GROOVE_PITCH, on=s3d.Frame(origin=(0, -LOWER_DEPTH + GROOVE_DEPTH / 2, GROOVE_START - EXTRUSION_OFFSET + GROOVE_WIDTH / 2)))
cutters = s3d.at(cutter, on=frames)
s3d.cut(part, cutters)