import sand3d as s3d

MAX_DIM = 100.0
NOZZLE_LENGTH = 80.0
THREAD_LENGTH = 12.0
CHAMFER_DISTANCE = 2.0
FLANGE_RADIUS = 20.0
FLANGE_THICKNESS = 5.0
NOZZLE_BASE_RADIUS = 12.0
NOZZLE_OUTLET_RADIUS = 4.0
WALL_THICKNESS = 2.0
HEX_HEIGHT = THREAD_LENGTH
HEX_RADIUS = NOZZLE_BASE_RADIUS + WALL_THICKNESS + 1.0
MOUNT_HOLE_DIAMETER = 5.0
MOUNT_HOLE_OFFSET = 15.0
VENT_HOLE_DIAMETER = 3.0
VENT_HOLE_COUNT = 6
COOLING_POCKET_DEPTH = 3.0
COOLING_POCKET_WIDTH = 10.0
COOLING_POCKET_HEIGHT = 8.0
FILLET_RADIUS = 1.0

px = FLANGE_RADIUS - MOUNT_HOLE_OFFSET
cap_z_bottom = NOZZLE_LENGTH - CHAMFER_DISTANCE
inner_base_radius = NOZZLE_BASE_RADIUS - WALL_THICKNESS
inner_outlet_radius = NOZZLE_OUTLET_RADIUS - WALL_THICKNESS
outer_taper_height = NOZZLE_LENGTH - THREAD_LENGTH - CHAMFER_DISTANCE

part = s3d.cylinder("flange", 2 * FLANGE_RADIUS, FLANGE_THICKNESS)
s3d.hole(part, MOUNT_HOLE_DIAMETER, on=s3d.grid(2, 2, 2 * px, 2 * px))
lower = s3d.cylinder("nozzle lower", 2 * NOZZLE_BASE_RADIUS, THREAD_LENGTH)
s3d.join(part, s3d.at(lower, z=0))
taper = s3d.cone("nozzle taper", 2 * NOZZLE_BASE_RADIUS, outer_taper_height, d2=2 * NOZZLE_OUTLET_RADIUS)
s3d.join(part, s3d.at(taper, z=THREAD_LENGTH))
hexagon = s3d.extrude("hex thread form", s3d.polygon(6, 2 * HEX_RADIUS), HEX_HEIGHT)
s3d.join(part, s3d.at(hexagon, z=FLANGE_THICKNESS, rz=30))
bore = s3d.cylinder("lower cavity", 2 * inner_base_radius, THREAD_LENGTH)
s3d.cut(part, s3d.at(bore, z=0))
inner_taper = s3d.cone("taper cavity", 2 * inner_base_radius, outer_taper_height, d2=2 * inner_outlet_radius)
s3d.cut(part, s3d.at(inner_taper, z=THREAD_LENGTH))
cap = s3d.cylinder("tip cap", 2 * NOZZLE_OUTLET_RADIUS, CHAMFER_DISTANCE)
s3d.join(part, s3d.at(cap, z=cap_z_bottom))
cap_bore = s3d.cylinder("tip opening", 2 * inner_outlet_radius, CHAMFER_DISTANCE + FLANGE_THICKNESS + WALL_THICKNESS)
s3d.cut(part, s3d.at(cap_bore, z=cap_z_bottom))
pocket_tool = s3d.box("cooling pocket tool", COOLING_POCKET_WIDTH, COOLING_POCKET_DEPTH + WALL_THICKNESS, COOLING_POCKET_HEIGHT)
s3d.cut(part, s3d.at(pocket_tool, y=FLANGE_RADIUS - COOLING_POCKET_DEPTH / 2, z=-COOLING_POCKET_HEIGHT / 2 + FLANGE_THICKNESS / 2))
s3d.fillet(part, FILLET_RADIUS, edges="side")