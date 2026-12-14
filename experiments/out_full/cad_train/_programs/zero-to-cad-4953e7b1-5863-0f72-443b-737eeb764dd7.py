import sand3d as s3d
INNER_DIAMETER = 12.0
OUTER_DIAMETER = 30.0
COLLAR_HEIGHT = 15.0
FILLET_RADIUS = 0.8
CHAMFER_DEPTH = 0.5
SET_SCREW_DIAMETER = 4.0
SET_SCREW_HEAD_DIAMETER = 6.5
SET_SCREW_HEAD_DEPTH = 2.5
RIB_WIDTH = 2.0
RIB_HEIGHT = 8.0
RIB_THICKNESS = 1.5
NUM_RIBS = 6
inner_radius = INNER_DIAMETER / 2
outer_radius = OUTER_DIAMETER / 2
wall_thickness = outer_radius - inner_radius
set_screw_offset = inner_radius + wall_thickness / 2
collar = s3d.revolve("collar", [(outer_radius, 0), (outer_radius, COLLAR_HEIGHT - FILLET_RADIUS), (outer_radius - FILLET_RADIUS, COLLAR_HEIGHT), (inner_radius, COLLAR_HEIGHT), (inner_radius, CHAMFER_DEPTH), (inner_radius + CHAMFER_DEPTH, 0)])
s3d.hole(collar, SET_SCREW_DIAMETER, on=(set_screw_offset, 0), cbore=(SET_SCREW_HEAD_DIAMETER, SET_SCREW_HEAD_DEPTH))
rib = s3d.extrude("rib", s3d.rect(RIB_THICKNESS, RIB_HEIGHT), COLLAR_HEIGHT)
ribs = s3d.at(rib, on=s3d.ring(NUM_RIBS, outer_radius - RIB_THICKNESS / 2))
s3d.join(collar, ribs)
