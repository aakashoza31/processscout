import sand3d as s3d

BODY_LENGTH = 40.0
BODY_DIA = 30.0
FLANGE_DIA = 60.0
FLANGE_THK = 8.0
CHAMFER_SIZE = 2.0
SET_SCREW_DIA = 4.0
SET_SCREW_DEPTH = 6.0
CENTRAL_BORE_DIA = 12.0
FLANGE_HOLE_DIA = 6.0
FLANGE_HOLE_COUNT = 4
FLANGE_HOLE_PITCH = 30.0
FILLET_RADIUS = 0.8
CLEARANCE = 1.0

body_radius = BODY_DIA / 2
flange_radius = FLANGE_DIA / 2
bore_radius = CENTRAL_BORE_DIA / 2
bore_mouth_radius_at_top = bore_radius + FILLET_RADIUS * (FLANGE_THK - FILLET_RADIUS) / (FILLET_RADIUS + CLEARANCE)
result = s3d.revolve("result", [(bore_radius, 0), (body_radius, 0), (body_radius, BODY_LENGTH), (flange_radius, BODY_LENGTH), (flange_radius, BODY_LENGTH + FLANGE_THK - CHAMFER_SIZE), (flange_radius - CHAMFER_SIZE, BODY_LENGTH + FLANGE_THK), (bore_mouth_radius_at_top, BODY_LENGTH + FLANGE_THK), (bore_radius, BODY_LENGTH + FLANGE_THK - FILLET_RADIUS)])
s3d.hole(result, FLANGE_HOLE_DIA, on=s3d.grid(FLANGE_HOLE_COUNT, 1, FLANGE_HOLE_PITCH).move(z=BODY_LENGTH), depth=FLANGE_THK + 2 * CLEARANCE)
screw_frame = s3d.Frame((BODY_DIA / 2 - SET_SCREW_DIA / 2 - CLEARANCE, 0, BODY_LENGTH / 2), normal=(1, 0, 0))
s3d.hole(result, SET_SCREW_DIA, on=screw_frame, depth=SET_SCREW_DEPTH + CLEARANCE)
