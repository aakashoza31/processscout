import sand3d as s3d

HANDLE_LENGTH = 80
HANDLE_WIDTH = 30
HANDLE_THICKNESS = 12
TRANSITION_FILLET = 3
SLOT_WIDTH = 8
SLOT_HEIGHT = 20
SLOT_OFFSET_FROM_CENTER = 25
CENTRAL_HOLE_DIAMETER = 6
RIB_WIDTH = 4
RIB_HEIGHT = 8
RIB_SPACING = 15
RIB_DEPTH = HANDLE_THICKNESS / 2
EDGE_CHAMFER = 1

base = s3d.box("Handle", HANDLE_LENGTH, HANDLE_WIDTH, HANDLE_THICKNESS)
s3d.fillet(base, TRANSITION_FILLET, edges="top")
s3d.hole(base, CENTRAL_HOLE_DIAMETER)
slot_depth = HANDLE_THICKNESS + 2
slot_center_y = SLOT_OFFSET_FROM_CENTER - slot_depth / 2
slot = s3d.at(s3d.box("Slot", SLOT_WIDTH, slot_depth, SLOT_HEIGHT), y=slot_center_y, z=-SLOT_HEIGHT / 2)
s3d.cut(base, slot)
s3d.chamfer(base, EDGE_CHAMFER, edges="side")

def grip_rib(x):
    rib = s3d.at(s3d.box("Grip rib", RIB_WIDTH, RIB_HEIGHT, RIB_DEPTH), x=x, z=HANDLE_THICKNESS - RIB_DEPTH / 2)
    s3d.fillet(rib, 1.5, edges="top")
    return rib

num_ribs = int((HANDLE_LENGTH - 2 * RIB_SPACING) // RIB_SPACING)
ribs = [grip_rib(-HANDLE_LENGTH / 2 + RIB_SPACING + i * RIB_SPACING) for i in range(num_ribs)]
s3d.join(base, ribs)
