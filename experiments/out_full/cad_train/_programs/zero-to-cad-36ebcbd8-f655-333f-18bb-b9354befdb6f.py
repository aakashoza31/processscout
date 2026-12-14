import sand3d as s3d
OUTER_DIAMETER_LARGE = 80.0
OUTER_DIAMETER_SMALL = 30.0
BODY_CYL_LENGTH = 40.0
CONE_LENGTH = 20.0
WALL_THICKNESS = 5.0
GUIDE_DIAMETER = 12.0
VENT_PORT_DIAMETER = 10.0
VENT_PORT_HEIGHT = 30.0
outer = s3d.revolve("Outer body", [(0, 0), (OUTER_DIAMETER_LARGE / 2, 0), (OUTER_DIAMETER_SMALL / 2, CONE_LENGTH), (OUTER_DIAMETER_SMALL / 2, CONE_LENGTH + BODY_CYL_LENGTH), (0, CONE_LENGTH + BODY_CYL_LENGTH)])
cavity = s3d.at(s3d.cylinder("Inner cavity cutter", OUTER_DIAMETER_SMALL - 2 * WALL_THICKNESS, CONE_LENGTH + BODY_CYL_LENGTH), z=0)
s3d.cut(outer, cavity)
guide_offset = (OUTER_DIAMETER_SMALL / 2 - WALL_THICKNESS) - GUIDE_DIAMETER / 2 + 0.5
guide = s3d.at(s3d.cylinder("Guide", GUIDE_DIAMETER, CONE_LENGTH + BODY_CYL_LENGTH), x=guide_offset)
s3d.join(outer, guide)
vent = s3d.at(s3d.cylinder("Vent cutter", VENT_PORT_DIAMETER, 2 * (OUTER_DIAMETER_LARGE / 2) + 2), ry=90, z=VENT_PORT_HEIGHT)
s3d.cut(outer, vent)