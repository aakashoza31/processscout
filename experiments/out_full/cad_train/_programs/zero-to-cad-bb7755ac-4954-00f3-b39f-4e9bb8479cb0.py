import sand3d as s3d

HEIGHT = 80.0
BASE_RADIUS = 30.0
TIP_RADIUS = 5.0
WALL_THICKNESS = 3.0
CHAMFER_SIZE = 2.0
FLANGE_HEIGHT = 5.0
FLANGE_THICKNESS = 2.0
FLANGE_HOLE_DIAMETER = 4.0
FLANGE_HOLE_RADIUS = 12.0
RIB_HEIGHT = 20.0
RIB_THICKNESS = 2.0
RIB_OFFSET = 5.0

cone_height = HEIGHT - FLANGE_HEIGHT
inner_base_radius = BASE_RADIUS - WALL_THICKNESS
inner_tip_radius = max(TIP_RADIUS - WALL_THICKNESS, WALL_THICKNESS / 2)
chamfer_start_z = HEIGHT - CHAMFER_SIZE
chamfer_start_radius = TIP_RADIUS + (BASE_RADIUS - TIP_RADIUS) * (HEIGHT - FLANGE_HEIGHT - chamfer_start_z) / cone_height
rib_width = BASE_RADIUS - RIB_OFFSET

flange = s3d.cylinder("flange", 2 * (BASE_RADIUS + FLANGE_THICKNESS), FLANGE_HEIGHT)
body = s3d.cone("outer taper", 2 * BASE_RADIUS, chamfer_start_z - FLANGE_HEIGHT, d2=2 * chamfer_start_radius)
body = s3d.at(body, z=FLANGE_HEIGHT)
tip = s3d.cone("chamfered tip", 2 * chamfer_start_radius, CHAMFER_SIZE, d2=2 * (TIP_RADIUS - CHAMFER_SIZE))
tip = s3d.at(tip, z=chamfer_start_z)
s3d.join(flange, body, tip)
cavity = s3d.cone("interior", 2 * inner_base_radius, HEIGHT - FLANGE_HEIGHT + WALL_THICKNESS, d2=2 * inner_tip_radius)
cavity = s3d.at(cavity, z=FLANGE_HEIGHT)
s3d.cut(flange, cavity)
s3d.hole(flange, FLANGE_HOLE_DIAMETER, on=s3d.ring(4, FLANGE_HOLE_RADIUS), depth=FLANGE_HEIGHT + WALL_THICKNESS)
rib = s3d.box("internal rib", rib_width, RIB_THICKNESS, RIB_HEIGHT)
rib = s3d.at(rib, z=HEIGHT - FLANGE_HEIGHT - RIB_HEIGHT)
s3d.join(flange, rib)