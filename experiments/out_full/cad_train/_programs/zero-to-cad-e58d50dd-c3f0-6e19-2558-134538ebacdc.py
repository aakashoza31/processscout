import sand3d as s3d
HANDLE_LENGTH = 80.0
HANDLE_WIDTH = 30.0
HANDLE_THICKNESS = 5.0
END_RADIUS = 15.0
RIB_WIDTH = 2.0
RIB_SPACING = 6.0
RIB_DEPTH = 1.0
POCKET_WIDTH = 4.0
POCKET_HEIGHT = 20.0
POCKET_DEPTH = 3.0
FILLET_RADIUS = 0.5
CHAMFER_DISTANCE = 0.4
handle = s3d.extrude("Handle", s3d.slot(HANDLE_LENGTH, HANDLE_WIDTH), HANDLE_THICKNESS)
rib_span = HANDLE_LENGTH - 2 * END_RADIUS - RIB_WIDTH
rib_count = int((HANDLE_LENGTH - 2 * END_RADIUS) // RIB_SPACING) + 1
rib_pitch = rib_span / (rib_count - 1)
rib = s3d.at(s3d.extrude("RibGroove", s3d.rect(RIB_WIDTH, HANDLE_WIDTH - 2 * FILLET_RADIUS), RIB_DEPTH), z=HANDLE_THICKNESS - RIB_DEPTH)
handle = s3d.cut(handle, s3d.at(rib, on=s3d.grid(rib_count, 1, rib_pitch)))
pocket = s3d.at(s3d.box("EndPocket", POCKET_DEPTH, POCKET_WIDTH, POCKET_HEIGHT), x=-HANDLE_LENGTH / 2 + POCKET_DEPTH / 2, z=HANDLE_THICKNESS / 2)
handle = s3d.cut(handle, pocket)
s3d.fillet(handle, FILLET_RADIUS, edges="cut")
s3d.chamfer(handle, CHAMFER_DISTANCE, edges="top", angle=30)