import sand3d as s3d
import math

CENTER_Y = 71.53
OUTER_RADIUS = 203.97
PLATE_THICKNESS = 80
EXTRUDE_OFFSET = 25
HOLE_RADIUS = 8

# Octagonal outline sketch points in mm, translated to put its bounding-box centre at Y=0; rounded to 0.01 mm.
OUTLINE_POINTS = [(-219.55, 23.24), (-138.81, 171.68), (23.24, 219.55), (171.68, 138.81), (219.55, -23.24), (138.81, -171.68), (-23.24, -219.55), (-171.68, -138.81)]
# Four through-hole sketch centres in mm, translated with the outline and rounded to 0.01 mm.
HOLE_POINTS = [(-87.50, 111.75), (87.50, 111.75), (120.00, -153.25), (-120.00, -153.25)]
plate = s3d.extrude("Octagonal plate", s3d.poly(OUTLINE_POINTS), PLATE_THICKNESS)
s3d.hole(plate, 2 * HOLE_RADIUS, on=[s3d.Frame((-87.50, 111.75, 0)), s3d.Frame((87.50, 111.75, 0)), s3d.Frame((120.00, -153.25, 0)), s3d.Frame((-120.00, -153.25, 0))])