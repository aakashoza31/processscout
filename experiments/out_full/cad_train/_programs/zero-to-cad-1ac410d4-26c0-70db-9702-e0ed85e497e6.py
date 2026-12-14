import sand3d as s3d

OUTER_DIA = 80
CAP_HEIGHT = 30
BASE_THICKNESS = 4
LIP_HEIGHT = 2
LIP_EXTRA_RADIUS = 5
WALL_THICKNESS = 2
RIB_THICKNESS = 3
RIB_WIDTH = 10
RIB_HEIGHT = 20
RIB_COUNT = 4
VENT_SLOT_WIDTH = 30
VENT_SLOT_LENGTH = 15
VENT_SLOT_DEPTH = 2
CHAMFER_SIZE = 0.5

outer_radius = OUTER_DIA / 2
inner_radius = outer_radius - WALL_THICKNESS
wall_height = CAP_HEIGHT - BASE_THICKNESS - LIP_HEIGHT

cap = s3d.cylinder("Cap", OUTER_DIA, BASE_THICKNESS)
wall = s3d.at(s3d.tube("Wall", OUTER_DIA, inner_radius * 2, wall_height), z=BASE_THICKNESS)
s3d.join(cap, wall)
lip = s3d.at(s3d.cylinder("Lip", OUTER_DIA + 2 * LIP_EXTRA_RADIUS, LIP_HEIGHT), z=CAP_HEIGHT - LIP_HEIGHT)
s3d.join(cap, lip)

rib = s3d.at(s3d.box("Rib", RIB_WIDTH, RIB_THICKNESS, RIB_HEIGHT), x=inner_radius + RIB_THICKNESS / 2, z=BASE_THICKNESS)
ribs = s3d.at(rib, on=s3d.ring(RIB_COUNT, 0))
s3d.join(cap, ribs)

s3d.pocket(cap, s3d.rect(VENT_SLOT_WIDTH, VENT_SLOT_LENGTH), depth=VENT_SLOT_DEPTH, on=cap.face("top"))
s3d.chamfer(cap, CHAMFER_SIZE, angle=30)