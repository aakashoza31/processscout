import sand3d as s3d

NOZZLE_LENGTH = 80.0
BASE_DIAMETER = 30.0
FLANGE_EXTENSION = 5.0
FLANGE_THICKNESS = 5.0
TIP_DIAMETER = 10.0
TAPER_LENGTH = 20.0
CENTRAL_BORE_DIA = 6.0
SPRAY_HOLE_DIA = 4.0
SPRAY_HOLE_COUNT = 6
SPRAY_HOLE_DEPTH = 5.0
MOUNT_HOLE_DIA = 5.0
MOUNT_HOLE_RADIUS = 40.0
CHAMFER_DISTANCE = 0.5

base_radius = BASE_DIAMETER / 2
flange_radius = base_radius + FLANGE_EXTENSION
tip_radius = TIP_DIAMETER / 2
body_top_z = NOZZLE_LENGTH - TAPER_LENGTH
body_shoulder_z = body_top_z - FLANGE_THICKNESS
chamfer_start_z = NOZZLE_LENGTH - CHAMFER_DISTANCE
spray_radius = tip_radius - SPRAY_HOLE_DIA / 2 - 1
cutter_clearance = SPRAY_HOLE_DIA / 2

profile = [
    (CENTRAL_BORE_DIA / 2, 0),
    (flange_radius, 0),
    (flange_radius, FLANGE_THICKNESS),
    (base_radius, FLANGE_THICKNESS),
    (base_radius, body_shoulder_z),
    (tip_radius, body_top_z),
    (tip_radius, chamfer_start_z),
    (tip_radius - CHAMFER_DISTANCE, NOZZLE_LENGTH),
    (CENTRAL_BORE_DIA / 2, NOZZLE_LENGTH),
]
nozzle = s3d.revolve("Nozzle", profile)
spray_cutter = s3d.cylinder("spray-hole-cutter", SPRAY_HOLE_DIA, SPRAY_HOLE_DEPTH + cutter_clearance)
spray_frames = s3d.ring(SPRAY_HOLE_COUNT, spray_radius).move(z=NOZZLE_LENGTH - SPRAY_HOLE_DEPTH + (SPRAY_HOLE_DEPTH + cutter_clearance) / 2)
s3d.cut(nozzle, s3d.at(spray_cutter, on=spray_frames))