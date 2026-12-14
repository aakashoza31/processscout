import sand3d as s3d
OUTER_DIAMETER = 80.0
WALL_THICKNESS = 5.0
RIM_HEIGHT = 15.0
FILLET_RADIUS = 2.0
CHAMFER_DISTANCE = 0.8
SET_SCREW_DIAMETER = 4.0
SET_SCREW_DEPTH = 6.0
RIB_WIDTH = 5.0
RIB_HEIGHT = 8.0
RIB_THICKNESS = 2.0
RIB_COUNT = 6
outer_radius = OUTER_DIAMETER / 2
inner_radius = outer_radius - WALL_THICKNESS
arc_center_r = inner_radius + FILLET_RADIUS / 2
arc_center_z = RIM_HEIGHT - FILLET_RADIUS / 2
arc_radius = FILLET_RADIUS / 2**0.5
rim_profile = s3d.poly([
    (outer_radius, 0),
    (outer_radius, RIM_HEIGHT - CHAMFER_DISTANCE),
    (outer_radius - CHAMFER_DISTANCE, RIM_HEIGHT),
    (inner_radius + FILLET_RADIUS + CHAMFER_DISTANCE, RIM_HEIGHT),
    (inner_radius + FILLET_RADIUS, RIM_HEIGHT - CHAMFER_DISTANCE),
    s3d.arc(center=(arc_center_r, arc_center_z), r=arc_radius, start=-135, end=45),
    (inner_radius, 0),
])
rim = s3d.revolve("Rim", rim_profile)
ribs = s3d.at(s3d.box("Rib", RIB_WIDTH, RIB_HEIGHT, RIB_THICKNESS), on=s3d.ring(RIB_COUNT, OUTER_DIAMETER / 2 + RIB_THICKNESS / 2))
s3d.join(rim, ribs)