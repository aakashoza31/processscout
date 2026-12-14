import sand3d as s3d
import math

SHROUD_OUTER_RADIUS = 40.0
SHROUD_BODY_LENGTH = 60.0
FLANGE_THICKNESS = 6.0
INLET_RADIUS = 15.0
OUTLET_RADIUS = 20.0
WALL_THICKNESS = 4.0
BOLT_HOLE_DIA = 4.0
BOLT_HOLE_COUNT = 6
BOLT_HOLE_RADIUS = 30.0
RIB_THICKNESS = 3.0
RIB_HEIGHT = 20.0
RIB_SPACING = 12.0
FILLET_RADIUS = 0.5

outer_height = SHROUD_BODY_LENGTH + FLANGE_THICKNESS
cavity_slope = (OUTLET_RADIUS - INLET_RADIUS) / SHROUD_BODY_LENGTH
cavity_bottom_radius = INLET_RADIUS - cavity_slope * FILLET_RADIUS
cavity_top_radius = OUTLET_RADIUS + cavity_slope * FILLET_RADIUS
cavity_cutter_height = SHROUD_BODY_LENGTH + 2 * FILLET_RADIUS
rib_count = 3
rib_x = INLET_RADIUS + WALL_THICKNESS / 2
rib_start_z = FLANGE_THICKNESS + RIB_SPACING

shroud = s3d.revolve("Shroud", [(0, 0), (SHROUD_OUTER_RADIUS, 0), (SHROUD_OUTER_RADIUS, outer_height), (0, outer_height)])
cavity = s3d.at(s3d.cone("cavity", 2 * cavity_bottom_radius, cavity_cutter_height, d2=2 * cavity_top_radius), z=FLANGE_THICKNESS + SHROUD_BODY_LENGTH / 2 - cavity_cutter_height / 2)
s3d.cut(shroud, cavity)
s3d.hole(shroud, BOLT_HOLE_DIA, on=s3d.ring(BOLT_HOLE_COUNT, BOLT_HOLE_RADIUS))
rib = s3d.box("rib", RIB_THICKNESS, RIB_HEIGHT, RIB_THICKNESS)
ribs = s3d.at(rib, x=rib_x, y=0, z=rib_start_z + RIB_THICKNESS / 2)
ribs = s3d.at(ribs, on=s3d.grid(1, 3, 0, RIB_SPACING))
s3d.join(shroud, ribs)
