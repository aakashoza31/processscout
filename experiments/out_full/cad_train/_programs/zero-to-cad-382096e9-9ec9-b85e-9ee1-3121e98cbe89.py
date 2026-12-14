import sand3d as s3d

OUTER_RADIUS = 30.0
INNER_RADIUS = 25.0
CAP_HEIGHT = 20.0
WALL_THICKNESS = 2.0
RIB_HEIGHT = 2.0
RIB_THICKNESS = 1.5
RIB_OVERLAP = 0.5
CHAMFER_DIST = 0.3
LATCH_WIDTH = 8.0
LATCH_THICKNESS = 4.0
LATCH_LENGTH = 10.0
LATCH_FLEX_WIDTH = 3.0
LATCH_FLEX_THICKNESS = 1.0
LATCH_Z = 12.0

base_inner = OUTER_RADIUS - WALL_THICKNESS / 2
latch_flex_center_x = base_inner - LATCH_FLEX_WIDTH / 2
latch_body_center_x = base_inner + LATCH_WIDTH / 2

cap = s3d.cylinder("Cap", 2 * OUTER_RADIUS, CAP_HEIGHT)
s3d.pocket(cap, s3d.circle(2 * INNER_RADIUS), depth=CAP_HEIGHT - (WALL_THICKNESS + 1), on=cap.face("top"))
rib = s3d.tube("Rib", 2 * (OUTER_RADIUS + RIB_HEIGHT), 2 * (OUTER_RADIUS - RIB_OVERLAP), RIB_THICKNESS)
rib = s3d.at(rib, z=CAP_HEIGHT / 2 - RIB_THICKNESS / 2)
s3d.join(cap, rib)

latch_flex = s3d.extrude("Latch flex", s3d.rect(LATCH_FLEX_WIDTH, LATCH_FLEX_THICKNESS), LATCH_LENGTH)
latch_flex = s3d.at(latch_flex, x=latch_flex_center_x, y=0, z=LATCH_Z - LATCH_LENGTH / 2 + CAP_HEIGHT / 2)
latch_body = s3d.extrude("Latch body", s3d.rect(LATCH_WIDTH, LATCH_THICKNESS), LATCH_LENGTH)
latch_body = s3d.at(latch_body, x=latch_body_center_x, y=0, z=LATCH_Z - LATCH_LENGTH / 2 + CAP_HEIGHT / 2)
s3d.join(latch_flex, latch_body)
s3d.join(cap, latch_flex)