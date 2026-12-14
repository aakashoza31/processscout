import sand3d as s3d

OUTER_WIDTH = 65.0
OUTER_HEIGHT = 45.0
OUTER_ROUND_RADIUS = 12.5
OUTER_ROUND_CENTER_Y = 12.5
DEPTH = 105.0
WALL = 2.0
BOTTOM = 3.0
CAVITY_DEPTH = 102.0
RIB_HEIGHT = 25.0
RIB_Y_START = 23.0
RIB_Y_END = 25.0

body_profile = s3d.poly([
    (-38.75, -22.5),
    (26.25, -22.5),
    s3d.arc(center=(26.25, -10.0), r=OUTER_ROUND_RADIUS, start=-90, end=90),
    (26.25, 22.5),
    (-38.75, 22.5),
])
body = s3d.extrude("Body", body_profile, DEPTH)

cavity_profile = s3d.poly([
    (-36.75, -20.5),
    (24.25, -20.5),
    (24.25, 20.5),
    (-36.75, 20.5),
])
side_profile = s3d.poly([
    (24.25, -20.5),
    (26.25, -20.5),
    s3d.arc(center=(26.25, -10.0), r=OUTER_ROUND_RADIUS - WALL, start=-90, end=90),
    (24.25, 0.5),
])
cavity = s3d.at(s3d.extrude("Cavity", cavity_profile, CAVITY_DEPTH), z=BOTTOM)
side_cavity = s3d.at(s3d.extrude("Side cavity", side_profile, CAVITY_DEPTH), z=BOTTOM)
s3d.cut(body, cavity, side_cavity)

rib_profile = s3d.rect(OUTER_WIDTH - 2 * WALL, RIB_Y_END - RIB_Y_START)
rib = s3d.extrude("Internal rib", rib_profile, RIB_HEIGHT)
rib = s3d.at(rib, x=-6.25, y=1.5, z=DEPTH - RIB_HEIGHT)
s3d.join(body, rib)
