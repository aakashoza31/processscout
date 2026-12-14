import sand3d as s3d
OUTER_RADIUS = 152.4
THICKNESS = 38.1
GROOVE_DEPTH = 152.908 - 150.8125
GROOVE_RADIUS = 150.8125
GROOVE_OUTER_RADIUS = 152.908
GROOVE1_START = 31.75
GROOVE1_END = 34.925
GROOVE2_START = 19.05
GROOVE2_END = 19.05
GROOVE3_START = 5.59
GROOVE3_END = 5.59
HOLE_RADIUS = 12.7
HOLE_DEPTH = 12.7

disk = s3d.cylinder("Disk", OUTER_RADIUS * 2, THICKNESS)
for start, end in [(GROOVE1_START, GROOVE1_END)]:
    band_width = end - start
    band_center = THICKNESS - (start + end) / 2
    outer = s3d.at(s3d.cylinder("groove outer", GROOVE_OUTER_RADIUS * 2, band_width), z=band_center - band_width / 2)
    core = s3d.at(s3d.cylinder("groove core", GROOVE_RADIUS * 2, band_width), z=band_center - band_width / 2)
    s3d.cut(disk, outer)
    s3d.join(disk, core)
s3d.hole(disk, HOLE_RADIUS * 2, depth=HOLE_DEPTH, on=(0, 0))