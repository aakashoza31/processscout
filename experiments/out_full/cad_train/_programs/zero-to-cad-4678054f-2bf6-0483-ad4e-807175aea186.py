import sand3d as s3d
OUTER_DIAMETER = 60.0
CAP_LENGTH = 30.0
WALL_THICKNESS = 3.0
FILLET_RADIUS = 2.0
VENT_WIDTH = 10.0
VENT_HEIGHT = 5.0
VENT_OFFSET_FROM_TOP = 5.0
GUSSET_COUNT = 6
GUSSET_HEIGHT = 15.0
GUSSET_BASE_WIDTH = 5.0
GUSSET_THICKNESS = 2.0
outer_radius = OUTER_DIAMETER / 2
inner_radius = outer_radius - WALL_THICKNESS
result = s3d.cylinder("Cap", OUTER_DIAMETER, CAP_LENGTH)
s3d.fillet(result, FILLET_RADIUS, edges="top")
cavity = s3d.at(s3d.cylinder("Cavity", 2 * inner_radius, CAP_LENGTH - 2 * WALL_THICKNESS), z=WALL_THICKNESS)
s3d.cut(result, cavity)
rib = s3d.box("Gusset", GUSSET_THICKNESS, GUSSET_BASE_WIDTH, GUSSET_HEIGHT)
ribs = s3d.at(rib, on=s3d.ring(GUSSET_COUNT, inner_radius - GUSSET_THICKNESS/2 + 0.3), z=(CAP_LENGTH-GUSSET_HEIGHT)/2)
s3d.join(result, ribs)
vent = s3d.at(s3d.box("Vent cutter", WALL_THICKNESS+0.2, VENT_WIDTH, VENT_HEIGHT), x=outer_radius-WALL_THICKNESS/2, y=0, z=CAP_LENGTH-VENT_OFFSET_FROM_TOP-VENT_HEIGHT/2)
s3d.cut(result, vent)