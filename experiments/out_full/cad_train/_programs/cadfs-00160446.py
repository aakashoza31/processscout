import sand3d as s3d

DISK_RADIUS = 50
RECESS_RADIUS = 48
RECESS_DEPTH = 2
BODY_DEPTH = 6
ARM_DEPTH = BODY_DEPTH
ARM_WIDTH = 1.8

part = s3d.cylinder("Plate", DISK_RADIUS * 2, BODY_DEPTH)

# The hand-laid tab outlines preserve the paired narrow arm widths and their angled ends.
TAB_OUTLINES = [
    [(-37.12, 33.50), (-71.54, 69.91), (-70.23, 71.15), (-35.89, 34.82)],
    [(36.69, 33.97), (70.80, 70.07), (72.11, 68.83), (37.77, 32.49)],
    [(-46.8, -50), (-55.36, -64.80), (-53.80, -65.70), (-45, -50)],
    [(45, -50), (52.95, -66.15), (54.56, -65.36), (46.8, -50)],
    [(-46.8, 0), (-45, 0), (-45, -50), (-46.8, -50)],
    [(45, 0), (46.8, 0), (46.8, -50), (45, -50)],
]
tabs = [s3d.extrude("Tab", s3d.poly(outline), ARM_DEPTH) for outline in TAB_OUTLINES]
s3d.join(part, tabs)
recess = s3d.at(s3d.cylinder("FrontRecessTool", RECESS_RADIUS * 2, RECESS_DEPTH), z=BODY_DEPTH - RECESS_DEPTH)
s3d.cut(part, recess)
s3d.at(part, x=-0.28, y=-2.50)