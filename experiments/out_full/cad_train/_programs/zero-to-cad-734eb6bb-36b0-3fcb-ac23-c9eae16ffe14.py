import sand3d as s3d

CLAMP_WIDTH = 80.0
CLAMP_HEIGHT = 60.0
CLAMP_THICKNESS = 8.0
SLOT_WIDTH = 30.0
SLOT_DEPTH = 4.0
CENTRAL_SLOT_WIDTH = 20.0
CENTRAL_SLOT_HEIGHT = 40.0
CLEARANCE_HOLE_DIA = 6.0
CLEARANCE_HOLE_OFFSET_X = 20.0
CHAMFER_DIST = 0.5
RIB_HEIGHT = 15.0
RIB_THICKNESS = 4.0
RIB_SPACING = 20.0
RIB_COUNT = int((CLAMP_WIDTH - 2 * RIB_SPACING) / RIB_SPACING) + 1

clamp = s3d.box("Clamp", CLAMP_WIDTH, CLAMP_HEIGHT, CLAMP_THICKNESS)
t_slot_profile = s3d.poly([
    (SLOT_WIDTH / 2, 0),
    (SLOT_WIDTH / 2, SLOT_DEPTH),
    s3d.arc(center=(0, SLOT_DEPTH), r=SLOT_WIDTH / 2, start=0, end=180),
    (-SLOT_WIDTH / 2, 0),
])
s3d.pocket(clamp, t_slot_profile, depth=SLOT_DEPTH, on=clamp.face("top"))
notch = s3d.box("notch tool", CENTRAL_SLOT_WIDTH, CENTRAL_SLOT_HEIGHT, CLAMP_THICKNESS)
notch = s3d.at(notch, y=CLAMP_HEIGHT / 2)
s3d.cut(clamp, notch)
rib_tools = s3d.at(
    s3d.box("rib pocket tool", RIB_THICKNESS, RIB_HEIGHT, RIB_THICKNESS),
    on=s3d.grid(RIB_COUNT, 1, RIB_SPACING),
    z=CLAMP_THICKNESS - RIB_THICKNESS,
)
s3d.cut(clamp, rib_tools)
s3d.chamfer(clamp, CHAMFER_DIST, edges="side")