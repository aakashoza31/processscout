import sand3d as s3d

LEFT_EDGE = -10.74
RIGHT_EDGE = 9.26
FLANGE_DEPTH = 1.6
RIB_INNER = 0.85
RIB_OUTER = 2.45
RIB_HEIGHT = 4.35
EXTRUSION_OFFSET = 25.0
EXTRUSION_DEPTH = 20.0

profile = s3d.poly([
    (LEFT_EDGE, -FLANGE_DEPTH),
    (RIGHT_EDGE, -FLANGE_DEPTH),
    (RIGHT_EDGE, 0.0),
    (RIB_OUTER, 0.0),
    (RIB_OUTER, RIB_HEIGHT),
    (RIB_INNER, RIB_HEIGHT),
    (RIB_INNER, 0.0),
    (-RIB_INNER, 0.0),
    (-RIB_INNER, RIB_HEIGHT),
    (-RIB_OUTER, RIB_HEIGHT),
    (-RIB_OUTER, 0.0),
    (LEFT_EDGE, 0.0),
])
profile_solid = s3d.extrude("Extruded profile", profile, EXTRUSION_DEPTH)
s3d.at(profile_solid, x=-(LEFT_EDGE + RIGHT_EDGE) / 2, y=FLANGE_DEPTH / 2, z=EXTRUSION_OFFSET)