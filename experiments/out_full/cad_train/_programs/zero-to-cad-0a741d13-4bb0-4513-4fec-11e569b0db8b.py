import sand3d as s3d

BODY_WIDTH = 60.0
BODY_HEIGHT = 30.0
BODY_THICKNESS = 8.0
RIB_WIDTH = 4.0
RIB_THICKNESS = 0.6
RIB_LENGTH_MARGIN = 4.0
RIB_FILLET_RADIUS = 0.3
HOLE_DIAMETER = 6.0
RIB_SPACING = RIB_WIDTH + 6.0
RADIUS_TIP = BODY_HEIGHT / 2.0
RIB_LENGTH = BODY_HEIGHT - 2 * RIB_LENGTH_MARGIN

body = s3d.extrude("Clip body", s3d.poly([
    (-BODY_WIDTH / 2, -BODY_HEIGHT / 2),
    (BODY_WIDTH / 2 - RADIUS_TIP, -BODY_HEIGHT / 2),
    s3d.arc(center=(BODY_WIDTH / 2 - RADIUS_TIP, 0), r=RADIUS_TIP, start=-90, end=90),
    (-BODY_WIDTH / 2, BODY_HEIGHT / 2),
]), BODY_THICKNESS)
ribs = s3d.at(s3d.extrude("Rib", s3d.rect(RIB_WIDTH, RIB_LENGTH), RIB_THICKNESS), on=s3d.grid(3, 1, RIB_SPACING), z=BODY_THICKNESS)
s3d.join(body, ribs)
s3d.fillet(body, RIB_FILLET_RADIUS, edges="side")
s3d.hole(body, HOLE_DIAMETER)