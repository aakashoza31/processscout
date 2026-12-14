import sand3d as s3d

OUTER_RADIUS = 47.78
EXTRUDE_DEPTH = 12.446
OFFSET_DISTANCE = 25.4
WALL_THICKNESS = 2.54

outer_diameter = 2 * OUTER_RADIUS
inner_diameter = outer_diameter - 2 * WALL_THICKNESS
part = s3d.at(s3d.cylinder("ShelledCylinder", outer_diameter, EXTRUDE_DEPTH), z=OFFSET_DISTANCE)
s3d.pocket(part, s3d.circle(inner_diameter), depth=EXTRUDE_DEPTH - WALL_THICKNESS, on=part.face("top"))