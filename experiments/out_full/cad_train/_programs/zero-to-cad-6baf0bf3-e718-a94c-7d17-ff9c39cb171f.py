import sand3d as s3d

RAIL_LENGTH = 100.0
RAIL_WIDTH = 30.0
RAIL_HEIGHT = 15.0
GROOVE_WIDTH = 10.0
GROOVE_DEPTH = 3.0
RIB_HEIGHT = 5.0
RIB_WIDTH = 2.0
RIB_TAB_LENGTH = 12.0
RIB_SPACING = 8.0
RIB_COUNT = 6
CLEARANCE_HOLE_DIAMETER = 4.0
HOLE_SPACING = 20.0
HOLE_COUNT = 4
CHAMFER_SIZE = 0.5
INNER_LENGTH = RAIL_LENGTH * 0.8
INNER_WIDTH = RAIL_WIDTH * 0.4

def rib_row(side):
    ribs = s3d.extrude("side ribs", s3d.rect(RIB_TAB_LENGTH, RIB_WIDTH), RIB_HEIGHT)
    return s3d.at(ribs, on=s3d.grid(RIB_COUNT, 1, RIB_SPACING).move(y=side * (RAIL_WIDTH / 2 + RIB_WIDTH / 2), z=(RAIL_HEIGHT - RIB_HEIGHT) / 2))

rail = s3d.extrude("rail", s3d.rect(RAIL_LENGTH, RAIL_WIDTH), RAIL_HEIGHT)
opening = s3d.at(s3d.extrude("opening tool", s3d.rect(INNER_LENGTH, INNER_WIDTH), RAIL_HEIGHT + 2 * CHAMFER_SIZE), z=-CHAMFER_SIZE)
s3d.cut(rail, opening)
s3d.chamfer(rail, CHAMFER_SIZE, angle=30)
groove_cutter_depth = GROOVE_DEPTH + CHAMFER_SIZE
groove = s3d.at(s3d.extrude("groove tool", s3d.rect(RAIL_LENGTH, GROOVE_WIDTH), groove_cutter_depth), z=RAIL_HEIGHT - groove_cutter_depth)
s3d.cut(rail, groove)
s3d.join(rail, rib_row(-1), rib_row(1))