import sand3d as s3d

OUTER_SIDE_RADIUS = 8.5
END_CENTER_OFFSET = 12.5
END_RADIUS = 4.0
HOLE_RADIUS = 1.65
CENTER_RADIUS = 6.0
PLATE_THICKNESS = 2.0
POCKET_DEPTH = 0.5

# Rounded sketch junctions; the paired landmarks mirror across both axes.
plate = s3d.extrude("ParametricPlate", s3d.poly([
    (-7.93, 3.06),
    s3d.arc(center=(0, 0), r=OUTER_SIDE_RADIUS, start=159.0, end=201.0),
    (-3.73, -13.94),
    s3d.arc(center=(0, -END_CENTER_OFFSET), r=END_RADIUS, start=201.1, end=338.9),
    (7.93, -3.06),
    s3d.arc(center=(0, 0), r=OUTER_SIDE_RADIUS, start=-21.0, end=21.0),
    (3.73, 13.94),
    s3d.arc(center=(0, END_CENTER_OFFSET), r=END_RADIUS, start=21.1, end=158.9),
]), PLATE_THICKNESS)
s3d.hole(plate, 2 * HOLE_RADIUS, on=[(0, END_CENTER_OFFSET), (0, -END_CENTER_OFFSET)])
s3d.pocket(plate, s3d.circle(2 * CENTER_RADIUS), depth=POCKET_DEPTH)