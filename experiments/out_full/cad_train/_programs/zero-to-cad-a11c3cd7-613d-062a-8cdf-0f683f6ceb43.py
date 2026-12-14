import sand3d as s3d

OUTER_DIAMETER = 80.0
THICKNESS = 6.0
WALL_THICKNESS = 1.5
CENTRAL_APERTURE_DIA = 30.0
VENT_DIA = 4.0
VENT_SPACING = 12.0
RIM_FILLET_RADIUS = 0.3

part = s3d.cylinder("Vented shell", OUTER_DIAMETER, THICKNESS)
cavity = s3d.at(s3d.cylinder("Interior cavity", OUTER_DIAMETER - 2 * WALL_THICKNESS, THICKNESS - 2 * WALL_THICKNESS), z=WALL_THICKNESS)
s3d.cut(part, cavity)
s3d.hole(part, CENTRAL_APERTURE_DIA)
s3d.hole(part, VENT_DIA, on=[(-24.5, -24.5), (-12.5, -24.5), (11.5, -24.5), (23.5, -24.5), (-24.5, -12.5), (23.5, -12.5), (-24.5, -0.5)])
s3d.hole(part, VENT_DIA, on=[(23.5, -0.5), (-24.5, 11.5), (23.5, 11.5), (-24.5, 23.5), (-12.5, 23.5), (11.5, 23.5), (23.5, 23.5)])
s3d.fillet(part, RIM_FILLET_RADIUS, edges="all")