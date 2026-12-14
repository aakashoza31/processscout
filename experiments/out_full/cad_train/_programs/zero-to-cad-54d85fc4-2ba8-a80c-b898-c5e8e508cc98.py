import sand3d as s3d

JAW_LENGTH = 80
JAW_BASE_WIDTH = 30
JAW_TIP_WIDTH = 10
JAW_HEIGHT = 20
SIDE_SLOT_WIDTH = 6
SLOT_OFFSET = 5
CHAMFER_DISTANCE = 2
HOLE_DIA = 4
RIB_THICKNESS = 3
RIB_HEIGHT = 8
RIB_SPACING = 20
SLOT_DEPTH = min(JAW_TIP_WIDTH, JAW_BASE_WIDTH - SLOT_OFFSET) - 2

jaw = s3d.extrude("jaw", s3d.poly([(0, 0), (JAW_BASE_WIDTH, 0), (JAW_TIP_WIDTH, JAW_HEIGHT), (0, JAW_HEIGHT)]), JAW_LENGTH)
jaw = s3d.at(jaw, x=-JAW_BASE_WIDTH/2, y=-JAW_HEIGHT/2)
epsilon = JAW_BASE_WIDTH/1000
slot_width = SLOT_DEPTH + epsilon
slot_tool = s3d.box("side slot", slot_width, SIDE_SLOT_WIDTH, JAW_LENGTH + 2*epsilon)
slot_tool = s3d.at(slot_tool, x=-JAW_BASE_WIDTH/2 + slot_width/2-epsilon, y=SLOT_OFFSET+SIDE_SLOT_WIDTH/2-JAW_HEIGHT/2, z=-epsilon)
jaw = s3d.cut(jaw, slot_tool)
hole_frames = [s3d.Frame((0, 0, z), normal=(1, 0, 0)) for z in (JAW_LENGTH/4, 3*JAW_LENGTH/4)]
jaw = s3d.hole(jaw, HOLE_DIA, depth=JAW_BASE_WIDTH, on=hole_frames)
rib_cut_depth = JAW_BASE_WIDTH-SLOT_OFFSET
for z in (10, 30, 50):
    pocket = s3d.box("rib pocket", rib_cut_depth+epsilon, RIB_THICKNESS, RIB_HEIGHT)
    pocket = s3d.at(pocket, x=-JAW_BASE_WIDTH/2+(rib_cut_depth+epsilon)/2-epsilon, y=JAW_HEIGHT/2-RIB_HEIGHT/2-JAW_HEIGHT/2, z=z-RIB_HEIGHT/2)
    jaw = s3d.cut(jaw, pocket)
s3d.chamfer(jaw, CHAMFER_DISTANCE, angle=30)