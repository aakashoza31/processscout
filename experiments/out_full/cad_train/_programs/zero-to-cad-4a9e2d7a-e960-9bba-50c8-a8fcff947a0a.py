import sand3d as s3d

BRACKET_HEIGHT = 50.0
FLANGE_THICKNESS = 10.0
FLANGE_OUTER_RADIUS = 30.0
BODY_OUTER_RADIUS = 20.0
WALL_THICKNESS = 3.0
HOLE_DIAMETER = 8.0
FILLET_RADIUS = 1.0
RIB_WIDTH = 4.0
RIB_HEIGHT = 20.0
RIB_THICKNESS = 2.5
POCKET_WIDTH = 12.0
POCKET_DEPTH = 4.0
POCKET_HEIGHT = 15.0

body_top = FLANGE_THICKNESS + BRACKET_HEIGHT
inner_body_radius = BODY_OUTER_RADIUS - WALL_THICKNESS
inner_top = body_top - WALL_THICKNESS
rib_center_x = BODY_OUTER_RADIUS - WALL_THICKNESS - RIB_THICKNESS / 2
rib_center_z = FLANGE_THICKNESS + BRACKET_HEIGHT / 2
pocket_center_x = BODY_OUTER_RADIUS + WALL_THICKNESS / 2
pocket_center_z = FLANGE_THICKNESS + BRACKET_HEIGHT / 2

solid = s3d.cylinder("bracket", 2 * FLANGE_OUTER_RADIUS, FLANGE_THICKNESS)
body = s3d.at(s3d.cylinder("body", 2 * BODY_OUTER_RADIUS, BRACKET_HEIGHT), z=FLANGE_THICKNESS)
s3d.join(solid, body)
cavity_depth = inner_top - FLANGE_THICKNESS
cavity = s3d.at(s3d.cylinder("cavity", 2 * inner_body_radius, cavity_depth), z=FLANGE_THICKNESS)
s3d.cut(solid, cavity)
side_frame = s3d.Frame((0, 0, FLANGE_THICKNESS + BRACKET_HEIGHT / 2), normal=(1, 0, 0), up=(0, 0, 1))
s3d.hole(solid, HOLE_DIAMETER, depth=BODY_OUTER_RADIUS * 2 + WALL_THICKNESS * 2, on=[side_frame])
rib = s3d.at(s3d.box("rib", RIB_THICKNESS, RIB_WIDTH, RIB_HEIGHT), x=rib_center_x, z=rib_center_z - RIB_HEIGHT / 2)
s3d.join(solid, rib)
pocket = s3d.at(s3d.box("pocket", POCKET_DEPTH, POCKET_WIDTH, POCKET_HEIGHT), x=pocket_center_x, z=pocket_center_z - POCKET_HEIGHT / 2)
s3d.cut(solid, pocket)
s3d.chamfer(solid, FILLET_RADIUS, angle=25)