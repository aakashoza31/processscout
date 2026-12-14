import sand3d as s3d

INLET_DIA = 30.0
EXIT_DIA = 15.0
NOZZLE_LEN = 40.0
HUB_DIA = 20.0
HUB_LEN = 20.0
WALL_THK = 4.0
THREAD_PITCH = 2.0
THREAD_LEN = HUB_LEN - 2.0
MOUNT_HOLE_DIA = 5.0
MOUNT_SPACING = 30.0
CHAMFER_DIST = 1.0
FILLET_RAD = 2.0

r_in = INLET_DIA / 2
r_out = EXIT_DIA / 2
r_hub = HUB_DIA / 2
r_in_i = r_in - WALL_THK
r_out_i = r_out - WALL_THK
r_hub_i = r_hub - WALL_THK

nozzle = s3d.revolve("Nozzle", [(r_in, 0), (r_out, NOZZLE_LEN), (r_hub, NOZZLE_LEN + HUB_LEN), (r_hub_i, NOZZLE_LEN + HUB_LEN), (r_out_i, NOZZLE_LEN), (r_in_i, 0)])
s3d.chamfer(nozzle, CHAMFER_DIST / 2, angle=30)