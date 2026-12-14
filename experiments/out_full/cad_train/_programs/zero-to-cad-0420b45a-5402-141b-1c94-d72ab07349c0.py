import sand3d as s3d

OUTER_WIDTH = 60
OUTER_HEIGHT = 25
BASE_THICKNESS = 5
LINE_WIDTH = 0.4
RIB_WIDTH = 2
RIB_HEIGHT = 3
RIB_SPACING = 6
RIB_LENGTH = 2
CENTRAL_HOLE_DIAMETER = 10
BLIND_HOLE_DEPTH = BASE_THICKNESS - 1
FILLET_RADIUS = 2
CHAMFER_DISTANCE = 0.5

base = s3d.extrude("base", s3d.rect(OUTER_WIDTH, BASE_THICKNESS), OUTER_HEIGHT)
s3d.at(base, y=-BASE_THICKNESS / 2)
s3d.fillet(base, FILLET_RADIUS, edges="bottom")
s3d.chamfer(base, CHAMFER_DISTANCE, edges="top")
rib_pitch = RIB_WIDTH + RIB_SPACING
rib_count = int((OUTER_WIDTH - 2 * RIB_SPACING + RIB_SPACING) // rib_pitch)
ribs = s3d.at(s3d.box("rib", RIB_WIDTH, RIB_LENGTH + LINE_WIDTH / 2, RIB_HEIGHT), on=s3d.grid(rib_count, 1, rib_pitch), y=0.9, z=(OUTER_HEIGHT - RIB_HEIGHT) / 2)
s3d.join(base, ribs)
s3d.hole(base, CENTRAL_HOLE_DIAMETER, depth=BLIND_HOLE_DEPTH, on=base.face("top").move(y=-BASE_THICKNESS / 2))