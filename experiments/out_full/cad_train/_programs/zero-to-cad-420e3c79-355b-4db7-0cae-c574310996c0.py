import sand3d as s3d
OUTER_DIAMETER = 40.0
CAP_HEIGHT = 20.0
WALL_THICKNESS = 4.0
INNER_DIAMETER = OUTER_DIAMETER - 2 * WALL_THICKNESS
POCKET_WIDTH = 10.0
POCKET_HEIGHT = 5.0
POCKET_DEPTH = 2.0
CHAMFER_SIZE = 1.0
RIB_WIDTH = 3.0
RIB_HEIGHT = 8.0
RIB_COUNT = 4
VENT_DIA = 4.0
VENT_OFFSET = 8.0
outer_radius = OUTER_DIAMETER / 2
inner_radius = INNER_DIAMETER / 2
cap = s3d.revolve("Cap", [(0, 0), (outer_radius, 0), (outer_radius, CAP_HEIGHT - CHAMFER_SIZE), (outer_radius - CHAMFER_SIZE, CAP_HEIGHT), (0, CAP_HEIGHT)])
s3d.hole(cap, INNER_DIAMETER, depth=CAP_HEIGHT - WALL_THICKNESS)
ribs = s3d.extrude("Rib", s3d.rect(RIB_WIDTH, RIB_HEIGHT), WALL_THICKNESS)
ribs = s3d.at(ribs, z=CAP_HEIGHT / 2)
ribs = s3d.at(ribs, on=s3d.ring(RIB_COUNT, inner_radius - WALL_THICKNESS / 2))
s3d.join(cap, ribs)
s3d.hole(cap, VENT_DIA, depth=WALL_THICKNESS + 0.1, on=s3d.Frame((outer_radius - WALL_THICKNESS / 2, VENT_OFFSET, CAP_HEIGHT / 2), normal=(0, 0, 1)))
s3d.pocket(cap, s3d.rect(POCKET_WIDTH, POCKET_DEPTH), depth=POCKET_HEIGHT, on=cap.face("top").move(y=outer_radius - POCKET_DEPTH / 2))