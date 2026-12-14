import sand3d as s3d
END_SPACING = 609.6
END_RADIUS = 60.96
HOLE_RADIUS = 45.72
BODY_DEPTH = 91.44
RIB_WIDTH = 30.48
RIB_HEIGHT = 7.62
body = s3d.extrude("Body", s3d.slot(END_SPACING + 2 * END_RADIUS, 2 * END_RADIUS), BODY_DEPTH)
s3d.hole(body, 2 * HOLE_RADIUS, on=s3d.grid(2, 1, END_SPACING))
rail = s3d.at(s3d.box("Rail", END_SPACING - 2 * END_RADIUS, RIB_WIDTH, RIB_HEIGHT), z=BODY_DEPTH)
s3d.join(body, rail)