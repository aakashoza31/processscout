import sand3d as s3d

OUTER_RADIUS = 40.0
INNER_RADIUS = 4.0
DEPTH = 3.0
SECTOR_START = 90.0
SECTOR_END = 180.0
ARC_SEGMENTS = 32

sector = s3d.poly([
    (0, OUTER_RADIUS),
    s3d.arc(center=(0, 0), r=OUTER_RADIUS, start=SECTOR_START, end=SECTOR_END),
    (-INNER_RADIUS, 0),
    s3d.arc(center=(0, 0), r=INNER_RADIUS, start=SECTOR_END, end=SECTOR_START),
])
s3d.extrude("Annular sector", sector, DEPTH)