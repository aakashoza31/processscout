import sand3d as s3d

OUTER_DIAMETER = 80.0
INNER_DIAMETER = 30.0
THICKNESS = 10.0
CLEARANCE_DIAMETER = 12.0
SLOT_WIDTH = 4.0
SLOT_DEPTH = OUTER_DIAMETER / 2 - INNER_DIAMETER / 2
NUM_SLOTS = 6
CHAMFER_DISTANCE = 1.0
TAB_WIDTH = 8.0
TAB_THICKNESS = 4.0
TAB_HEIGHT = 6.0
NUM_TABS = 4
TAB_EDGE_CHAMFER = 0.5

plate = s3d.cylinder("ParametricMountingPlate", OUTER_DIAMETER, THICKNESS)
s3d.hole(plate, CLEARANCE_DIAMETER)
slot_profile = s3d.rect(SLOT_WIDTH, SLOT_DEPTH, chamfer=CHAMFER_DISTANCE)
slot_tool = s3d.extrude("slot cutter", slot_profile, THICKNESS * 3, both=True)
slot_radius = INNER_DIAMETER / 2 + SLOT_DEPTH / 2
s3d.cut(plate, s3d.at(slot_tool, on=s3d.ring(NUM_SLOTS, slot_radius)))

def tab(frame):
    piece = s3d.box("mounting tab", TAB_WIDTH, TAB_THICKNESS, TAB_HEIGHT)
    return s3d.at(piece, z=(THICKNESS-TAB_HEIGHT)/2, on=frame)

tabs = [tab(frame) for frame in s3d.ring(NUM_TABS, OUTER_DIAMETER/2 + TAB_HEIGHT/2)]
s3d.join(plate, tabs)
s3d.chamfer(plate, TAB_EDGE_CHAMFER)