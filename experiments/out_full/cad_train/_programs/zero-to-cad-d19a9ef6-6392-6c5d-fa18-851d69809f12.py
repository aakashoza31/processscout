import sand3d as s3d

SLIPWAY_LENGTH = 80.0
SLIPWAY_WIDTH = 50.0
SLIPWAY_DEPTH = 30.0
WALL_THICKNESS = 3.0
FILLET_RADIUS = 2.0
HOLE_DIAMETER = 10.0
HOLE_OFFSET_ALONG_LENGTH = 20.0
RIB_THICKNESS = 2.0
RIB_HEIGHT = 12.0
RIB_COUNT = 3

inner_length = SLIPWAY_LENGTH - 2 * WALL_THICKNESS
cavity_depth = SLIPWAY_DEPTH - 2 * WALL_THICKNESS
rib_spacing = (inner_length - RIB_COUNT * RIB_THICKNESS) / (RIB_COUNT + 1)
body = s3d.extrude("slipway_body", s3d.rect(SLIPWAY_LENGTH, SLIPWAY_WIDTH, r=FILLET_RADIUS), SLIPWAY_DEPTH)
cavity = s3d.extrude("interior_cavity", s3d.rect(inner_length, SLIPWAY_WIDTH - 2 * WALL_THICKNESS, r=FILLET_RADIUS), cavity_depth)
s3d.at(cavity, z=WALL_THICKNESS)
s3d.cut(body, cavity)
s3d.hole(body, HOLE_DIAMETER, on=(-SLIPWAY_LENGTH / 2 + HOLE_OFFSET_ALONG_LENGTH, 0))
rib_pitch = rib_spacing + RIB_THICKNESS
rib_frames = s3d.grid(RIB_COUNT, 1, rib_pitch).move(z=WALL_THICKNESS)
rib = s3d.extrude("rib", s3d.rect(RIB_THICKNESS, SLIPWAY_WIDTH - 2 * WALL_THICKNESS), RIB_HEIGHT)
ribs = s3d.at(rib, on=rib_frames)
s3d.join(body, ribs)
s3d.chamfer(body, FILLET_RADIUS / 2, angle=30)