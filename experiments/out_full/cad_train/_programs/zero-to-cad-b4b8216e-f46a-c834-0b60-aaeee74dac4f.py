import sand3d as s3d
import math

INLET_DIAMETER = 30.0
INLET_LENGTH = 40.0
FLARE_DIAMETER = 60.0
FLARE_LENGTH = 30.0
WALL_THICKNESS = 2.0
BOLT_HOLE_DIAMETER = 6.0
BOLT_HEAD_DIAMETER = 12.0
BOLT_HEAD_DEPTH = 4.0
CHAMFER_DISTANCE = 0.5
RIB_WIDTH = 5.0
RIB_HEIGHT = 8.0
RIB_SPACING = 30.0

outer_inlet_radius = INLET_DIAMETER / 2
outer_flare_radius = FLARE_DIAMETER / 2
inner_inlet_radius = outer_inlet_radius - WALL_THICKNESS
flare_slope = (outer_flare_radius - outer_inlet_radius) / FLARE_LENGTH
inner_flare_radius = outer_flare_radius - WALL_THICKNESS * math.sqrt(1 + flare_slope ** 2)
inner_cavity_top = INLET_LENGTH + FLARE_LENGTH - WALL_THICKNESS
inner_transition_length = inner_cavity_top - INLET_LENGTH
rib_extrusion = WALL_THICKNESS + 0.5
rib_count = int(360 / RIB_SPACING)
rib_radius = INLET_DIAMETER / 2 + WALL_THICKNESS / 2

outer = s3d.revolve("Muffler body", [(0, 0), (outer_inlet_radius, 0), (outer_inlet_radius, INLET_LENGTH), (outer_flare_radius, INLET_LENGTH + FLARE_LENGTH), (0, INLET_LENGTH + FLARE_LENGTH)])
inner = s3d.revolve("Cavity", [(0, WALL_THICKNESS), (inner_inlet_radius, WALL_THICKNESS), (inner_inlet_radius, INLET_LENGTH), (inner_flare_radius, inner_cavity_top), (0, inner_cavity_top)])
s3d.cut(outer, inner)
s3d.hole(outer, BOLT_HOLE_DIAMETER, on=outer.face("bottom"), cbore=(BOLT_HEAD_DIAMETER, BOLT_HEAD_DEPTH))
rib = s3d.box("Rib", RIB_WIDTH, RIB_HEIGHT, rib_extrusion)
ribs = s3d.at(rib, on=s3d.ring(rib_count, rib_radius))
ribs = s3d.at(ribs, z=INLET_LENGTH / 2)
s3d.join(outer, ribs)
s3d.chamfer(outer, CHAMFER_DISTANCE, angle=30)
