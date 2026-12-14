import sand3d as s3d

OVERALL_DIAMETER = 70.0
CAP_HEIGHT = 30.0
WALL_THICK_OUTER = 4.0
WALL_THICK_INNER = 3.0
GAP_THICK = 2.0
VENT_WIDTH = 5.0
VENT_HEIGHT = 8.0
VENT_DEPTH = 6.0
CHAMFER_DIST = 0.8
GROOVE_OUTER_RADIUS = 28.0
GROOVE_WIDTH = 1.5
GROOVE_DEPTH = 2.0
RIB_HEIGHT = 4.0
RIB_OFFSET_FACTOR = 0.3
outer_radius = OVERALL_DIAMETER / 2
inner_core_radius = outer_radius - WALL_THICK_OUTER - GAP_THICK - WALL_THICK_INNER
rib_z = CAP_HEIGHT * RIB_OFFSET_FACTOR
slot_x = outer_radius - WALL_THICK_OUTER / 2
slot_extra_depth = WALL_THICK_OUTER
rib_outer_radius = inner_core_radius + WALL_THICK_INNER + GAP_THICK
rib_inner_radius = inner_core_radius + WALL_THICK_INNER
body = s3d.revolve("Body", [(0,0),(inner_core_radius,0),(inner_core_radius,CAP_HEIGHT),(inner_core_radius+WALL_THICK_INNER,CAP_HEIGHT),(inner_core_radius+WALL_THICK_INNER+GAP_THICK,CAP_HEIGHT),(outer_radius,CAP_HEIGHT),(outer_radius,0)])
body = s3d.at(body, rx=-90, z=outer_radius)
s3d.chamfer(body, CHAMFER_DIST, angle=1)
rib = s3d.tube("rib", rib_outer_radius*2, rib_inner_radius*2, RIB_HEIGHT)
rib = s3d.at(rib, z=outer_radius+rib_z)
s3d.join(body, rib)
slot = s3d.box("VentSlot", VENT_DEPTH, VENT_WIDTH, VENT_HEIGHT)
slot = s3d.at(slot, x=slot_x, y=0, z=outer_radius+CAP_HEIGHT/2-VENT_HEIGHT/2)
s3d.cut(body, slot)
groove_outer = s3d.cylinder("GrooveOuter", GROOVE_OUTER_RADIUS*2, GROOVE_DEPTH*2)
groove_inner = s3d.cylinder("GrooveInner", (GROOVE_OUTER_RADIUS-GROOVE_WIDTH)*2, GROOVE_DEPTH*2+slot_extra_depth)
groove = s3d.cut(groove_outer, groove_inner)
groove = s3d.at(groove, z=outer_radius+rib_z+RIB_HEIGHT-GROOVE_DEPTH/2-GROOVE_DEPTH)
s3d.cut(body, groove)