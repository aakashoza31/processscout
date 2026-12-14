import sand3d as s3d

LENGTH = 72.0
WIDTH = 9.0
THICKNESS = 3.6
HOLE_RADIUS = 2.5
COUNTERBORE_RADIUS = 2.9
COUNTERBORE_DEPTH = 1.5
HOLE_SPACING = 12.5
HOLE_COUNT = 6
TAB_WIDTH = 0.5
TAB_HEIGHT = 4.0
TAB_THICKNESS = 1.0

body = s3d.extrude("Strip", s3d.slot(LENGTH, WIDTH), THICKNESS)
s3d.hole(body, HOLE_RADIUS * 2, depth=COUNTERBORE_DEPTH,
         on=s3d.grid(HOLE_COUNT, 1, HOLE_SPACING, 0))
s3d.hole(body, COUNTERBORE_RADIUS * 2, depth=THICKNESS, on=(12.5, 0))
tabs = s3d.at(s3d.box("Tab", TAB_WIDTH, TAB_THICKNESS, TAB_HEIGHT),
              on=[s3d.Frame((x, 0, THICKNESS)) for x in [-8.75, -7.0, -1.0, -0.25]])
s3d.join(body, tabs)