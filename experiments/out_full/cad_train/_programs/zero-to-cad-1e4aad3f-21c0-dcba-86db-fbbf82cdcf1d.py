import sand3d as s3d

WIDTH = 30
DEPTH = 30
THICKNESS = 2
CORNER = 0.8
OPENING = 3

outline = s3d.poly([(-15, -15), (10, -15), (15, -10), (15, 0), (0, 0), (0, 10), (15, 10), (15, 12), (12, 15), (-12, 15), (-15, 12)], fillet=CORNER)
plate = s3d.extrude("plate", outline, THICKNESS)
opening = s3d.extrude("square opening tool", s3d.rect(OPENING, OPENING), THICKNESS)
opening = s3d.at(opening, x=5, y=12)
s3d.cut(plate, opening)